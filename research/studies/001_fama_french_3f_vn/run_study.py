"""Fama-French 3-Factor Model Empirical Test on Vietnamese Non-Financial Equities (2021-01 to 2026-11)."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm

from neo_research.db import ResearchDB

STUDY_DIR = Path(__file__).resolve().parent
RESEARCH_ROOT = STUDY_DIR.parents[1]
CACHE_DIR = RESEARCH_ROOT / "outputs" / "data_cache"
FIGURES_DIR = RESEARCH_ROOT / "outputs" / "figures"

# Explicit exclusion list: Banks, Securities/Finance, Insurance, ETF
BANKS = {
    "ACB", "BID", "CTG", "EIB", "HDB", "LPB", "MBB", "MSB", "NAB",
    "OCB", "SHB", "SSB", "STB", "TCB", "TPB", "VCB", "VIB", "VPB",
}
SECURITIES_FINANCE = {
    "BSI", "CTS", "DSE", "EVF", "FTS", "HCM", "SSI", "TCX",
    "VCI", "VCK", "VIX", "VND", "VPX",
}
INSURANCE = {"BVH"}
ETF = {"FUEVFVND"}
EXCLUDED_SYMBOLS = BANKS | SECURITIES_FINANCE | INSURANCE | ETF

START_DATE = "2021-01-01"
END_DATE = "2026-11-30"
RF_ANNUAL_BASE = 0.045
RF_ANNUAL_SENSITIVITY = [0.035, 0.045, 0.055]


def quarter_available_date(year: int, quarter: int) -> pd.Timestamp:
    """Return quarter-end + 3 months lag (month-end) to prevent look-ahead bias."""
    q_month = quarter * 3
    q_end = pd.Timestamp(year=year, month=q_month, day=1) + pd.offsets.MonthEnd(0)
    return (q_end + pd.DateOffset(months=3)) + pd.offsets.MonthEnd(0)


def load_datasets(db: ResearchDB) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load tickers, daily prices, and quarterly fundamentals (with local pickle cache)."""
    tickers = db.load_or_cache(
        CACHE_DIR / "market_tickers.pkl",
        lambda: db.fetch_tickers(),
    )
    prices = db.load_or_cache(
        CACHE_DIR / "market_prices_2021_202611.pkl",
        lambda: db.fetch_prices_rest(start_date=START_DATE, end_date=END_DATE),
    )
    fundamentals = db.load_or_cache(
        CACHE_DIR / "financial_fundamentals_Q.pkl",
        lambda: db.fetch_fundamentals_rest(period_type="Q"),
    )
    return tickers, prices, fundamentals


def prepare_monthly_panel(
    tickers: pd.DataFrame,
    prices: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.Series]:
    """Compute monthly returns & month-end market cap for non-financial equities and VNINDEX."""
    prices = prices.copy()
    prices["trade_date"] = pd.to_datetime(prices["trade_date"])
    prices = prices.sort_values(["symbol", "trade_date"])

    # Effective adjusted price & market cap
    prices["px"] = prices["adj_close"].fillna(prices["close_price_adjusted"]).fillna(prices["close"]).astype(float)
    prices["mcap"] = prices["market_cap"].astype(float)
    fallback_mcap = prices["close"].astype(float) * prices["total_shares"].astype(float)
    prices["mcap"] = prices["mcap"].fillna(fallback_mcap)

    prices["ym"] = prices["trade_date"].dt.to_period("M")

    # Month-end snapshot per symbol
    monthly = (
        prices.groupby(["symbol", "ym"], as_index=False)
        .agg(
            trade_date=("trade_date", "last"),
            px=("px", "last"),
            mcap=("mcap", "last"),
        )
        .sort_values(["symbol", "ym"])
    )
    monthly["month_end"] = monthly["ym"].dt.to_timestamp("M")
    monthly["ret"] = monthly.groupby("symbol")["px"].pct_change()
    monthly["lag_mcap"] = monthly.groupby("symbol")["mcap"].shift(1)

    # Extract VNINDEX market return
    vni = monthly[monthly["symbol"] == "VNINDEX"].set_index("month_end")["ret"].dropna()

    # Filter non-benchmark, non-financial universe
    benchmarks = set(tickers.loc[tickers["is_benchmark"] == True, "symbol"].tolist())
    valid_stocks = monthly[
        (~monthly["symbol"].isin(benchmarks)) & (~monthly["symbol"].isin(EXCLUDED_SYMBOLS))
    ].copy()

    return valid_stocks, vni


def prepare_fundamentals(fundamentals: pd.DataFrame) -> pd.DataFrame:
    """Prepare quarterly book equity with a strict 3-month availability lag."""
    f = fundamentals.copy()
    f = f[(f["period_type"] == "Q") & (f["quarter"].between(1, 4))].copy()
    f["total_equity"] = pd.to_numeric(f["total_equity"], errors="coerce")
    f = f[f["total_equity"] > 0].copy()
    f["available_date"] = [
        quarter_available_date(int(y), int(q))
        for y, q in zip(f["year"], f["quarter"])
    ]
    f = f.sort_values(["symbol", "available_date", "year", "quarter"])
    # Keep latest report if duplicate available_date
    f = f.drop_duplicates(subset=["symbol", "available_date"], keep="last")
    return f[["symbol", "year", "quarter", "available_date", "total_equity"]]


def build_ff3_factors(
    monthly_stocks: pd.DataFrame,
    fundamentals: pd.DataFrame,
    vni_ret: pd.Series,
    rf_annual: float = RF_ANNUAL_BASE,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Form quarterly-rebalanced 2x3 (Size x B/M) portfolios and compute Rm-Rf, SMB, HML."""
    # Rebalance dates: quarter-ends (Mar, Jun, Sep, Dec)
    all_months = sorted(monthly_stocks["month_end"].unique())
    rebalance_dates = [m for m in all_months if m.month in (3, 6, 9, 12)]

    # Map each holding month m to the most recent rebalance_date < m (strictly forward holding)
    assignments: list[pd.DataFrame] = []
    for reb_date in rebalance_dates:
        # Cross-section at reb_date
        cs_price = monthly_stocks[monthly_stocks["month_end"] == reb_date][
            ["symbol", "mcap"]
        ].dropna()
        cs_price = cs_price[cs_price["mcap"] > 0]

        # Latest fundamental available on or before reb_date (already lagged 3 months)
        f_avail = fundamentals[fundamentals["available_date"] <= reb_date]
        f_latest = f_avail.groupby("symbol", as_index=False).last()[["symbol", "total_equity"]]

        merged = cs_price.merge(f_latest, on="symbol", how="inner")
        if len(merged) < 10:
            continue

        merged["bm"] = merged["total_equity"] / merged["mcap"]
        merged = merged[merged["bm"] > 0].copy()

        size_med = merged["mcap"].median()
        bm_q30 = merged["bm"].quantile(0.30)
        bm_q70 = merged["bm"].quantile(0.70)

        merged["size_grp"] = np.where(merged["mcap"] <= size_med, "S", "B")
        merged["bm_grp"] = np.where(
            merged["bm"] <= bm_q30,
            "L",
            np.where(merged["bm"] <= bm_q70, "M", "H"),
        )
        merged["port"] = merged["size_grp"] + merged["bm_grp"]
        merged["reb_date"] = reb_date

        # Apply to the next 3 months (reb_date + 1M, +2M, +3M)
        for offset in (1, 2, 3):
            hold_month = (reb_date + pd.DateOffset(months=offset)) + pd.offsets.MonthEnd(0)
            tmp = merged[["symbol", "port", "reb_date"]].copy()
            tmp["month_end"] = hold_month
            assignments.append(tmp)

    assign_df = pd.concat(assignments, ignore_index=True)

    # Merge assignments with actual monthly returns & lagged mcap
    panel = monthly_stocks.merge(assign_df, on=["symbol", "month_end"], how="inner")
    panel = panel.dropna(subset=["ret", "lag_mcap"]).copy()
    panel = panel[panel["lag_mcap"] > 0]

    # Value-weighted portfolio returns
    panel["w_ret"] = panel["lag_mcap"] * panel["ret"]
    port_ret = (
        panel.groupby(["month_end", "port"], as_index=False)
        .agg(sum_w_ret=("w_ret", "sum"), sum_w=("lag_mcap", "sum"))
    )
    port_ret["vw_ret"] = port_ret["sum_w_ret"] / port_ret["sum_w"]
    port_wide = port_ret.pivot(index="month_end", columns="port", values="vw_ret").dropna()

    # Keep within study end date
    port_wide = port_wide[port_wide.index <= pd.Timestamp(END_DATE)]

    rf_monthly = (1.0 + rf_annual) ** (1.0 / 12.0) - 1.0
    factors = pd.DataFrame(index=port_wide.index)
    factors["Mkt_RF"] = vni_ret.reindex(port_wide.index) - rf_monthly
    factors["SMB"] = (
        (port_wide["SL"] + port_wide["SM"] + port_wide["SH"]) / 3.0
        - (port_wide["BL"] + port_wide["BM"] + port_wide["BH"]) / 3.0
    )
    factors["HML"] = (
        (port_wide["SH"] + port_wide["BH"]) / 2.0
        - (port_wide["SL"] + port_wide["BL"]) / 2.0
    )
    factors["RF"] = rf_monthly
    factors = factors.dropna()

    port_excess = port_wide.loc[factors.index].sub(factors["RF"], axis=0)
    return factors, port_excess


def grs_test(alphas: np.ndarray, residuals: np.ndarray, factors_df: pd.DataFrame) -> tuple[float, float]:
    """Compute Gibbons-Ross-Shanken (1989) F-statistic and p-value for H0: all alphas = 0."""
    T, N = residuals.shape
    K = factors_df.shape[1]
    f_bar = factors_df.mean(axis=0).to_numpy()
    sigma_f = np.cov(factors_df.to_numpy().T, ddof=1)
    sigma_e = (residuals.T @ residuals) / (T - K - 1)

    inv_sigma_f = np.linalg.inv(sigma_f)
    inv_sigma_e = np.linalg.inv(sigma_e)

    denom = 1.0 + float(f_bar.T @ inv_sigma_f @ f_bar)
    quad_alpha = float(alphas.T @ inv_sigma_e @ alphas)
    grs_stat = ((T - N - K) / N) * (quad_alpha / denom)
    p_val = float(1.0 - stats.f.cdf(grs_stat, N, T - N - K))
    return float(grs_stat), p_val


def run_regressions(factors: pd.DataFrame, port_excess: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, float]]:
    """Run Newey-West HAC OLS for each of the 6 test portfolios and compute GRS test."""
    X = sm.add_constant(factors[["Mkt_RF", "SMB", "HML"]])
    rows = []
    alphas = []
    resid_list = []

    for col in ["SL", "SM", "SH", "BL", "BM", "BH"]:
        y = port_excess[col]
        model = sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
        alphas.append(float(model.params["const"]))
        resid_list.append(model.resid.to_numpy())
        rows.append(
            {
                "portfolio": col,
                "alpha_m": float(model.params["const"]),
                "t_alpha": float(model.tvalues["const"]),
                "p_alpha": float(model.pvalues["const"]),
                "beta_mkt": float(model.params["Mkt_RF"]),
                "t_mkt": float(model.tvalues["Mkt_RF"]),
                "beta_smb": float(model.params["SMB"]),
                "t_smb": float(model.tvalues["SMB"]),
                "p_smb": float(model.pvalues["SMB"]),
                "beta_hml": float(model.params["HML"]),
                "t_hml": float(model.tvalues["HML"]),
                "p_hml": float(model.pvalues["HML"]),
                "adj_r2": float(model.rsquared_adj),
            }
        )

    resid_mat = np.column_stack(resid_list)
    grs_f, grs_p = grs_test(np.array(alphas), resid_mat, factors[["Mkt_RF", "SMB", "HML"]])
    return pd.DataFrame(rows), {"grs_f": grs_f, "grs_p": grs_p, "T": float(len(factors))}


def save_figures(factors: pd.DataFrame, reg_df: pd.DataFrame) -> None:
    """Generate and save cumulative factor return and regression summary charts."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Cumulative factor returns
    cum = (1.0 + factors[["Mkt_RF", "SMB", "HML"]]).cumprod() - 1.0
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(cum.index, cum["Mkt_RF"] * 100, label="Mkt - Rf (VNINDEX)", linewidth=2)
    ax.plot(cum.index, cum["SMB"] * 100, label="SMB (Small - Big)", linewidth=2)
    ax.plot(cum.index, cum["HML"] * 100, label="HML (High - Low B/M)", linewidth=2)
    ax.axhline(0, color="gray", linestyle="--", linewidth=0.8)
    ax.set_title("Cumulative Fama-French 3-Factor Returns (VN Non-Financials)")
    ax.set_ylabel("Cumulative Return (%)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "001_ff3f_cumulative_factors.png", dpi=150)
    plt.close(fig)

    # 2. Regression Adj-R2 & Factor Loadings
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    x = np.arange(len(reg_df))
    w = 0.25
    axes[0].bar(x - w, reg_df["beta_mkt"], width=w, label="Beta Mkt")
    axes[0].bar(x, reg_df["beta_smb"], width=w, label="Beta SMB")
    axes[0].bar(x + w, reg_df["beta_hml"], width=w, label="Beta HML")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(reg_df["portfolio"])
    axes[0].axhline(0, color="gray", linestyle="--", linewidth=0.8)
    axes[0].set_title("Factor Loadings across 6 Test Portfolios")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    axes[1].bar(reg_df["portfolio"], reg_df["adj_r2"] * 100, color="#2b6cb0")
    axes[1].set_ylim(0, 100)
    axes[1].set_ylabel("Adjusted R² (%)")
    axes[1].set_title("Model Explanatory Power (Adjusted R²)")
    axes[1].grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "001_ff3f_regression_summary.png", dpi=150)
    plt.close(fig)


def main() -> None:
    db = ResearchDB()
    tickers, prices, fundamentals = load_datasets(db)
    monthly_stocks, vni_ret = prepare_monthly_panel(tickers, prices)
    fund_q = prepare_fundamentals(fundamentals)

    n_universe = monthly_stocks["symbol"].nunique()
    print(f"Non-financial equity universe: {n_universe} symbols (excluded {len(EXCLUDED_SYMBOLS)} financial/ETF symbols).")

    factors, port_excess = build_ff3_factors(monthly_stocks, fund_q, vni_ret, rf_annual=RF_ANNUAL_BASE)
    print(f"Effective sample: {factors.index.min().strftime('%Y-%m')} to {factors.index.max().strftime('%Y-%m')} (T = {len(factors)} months)")

    # Factor summary & t-tests
    factor_stats = {}
    print("\n=== Factor Summary (Monthly) ===")
    for col in ["Mkt_RF", "SMB", "HML"]:
        s = factors[col]
        t_stat, p_val = stats.ttest_1samp(s.to_numpy(), 0.0)
        ann_mean = float(s.mean() * 12.0)
        factor_stats[col] = {
            "mean_m": float(s.mean()),
            "std_m": float(s.std(ddof=1)),
            "ann_mean": ann_mean,
            "t_stat": float(t_stat),
            "p_value": float(p_val),
        }
        print(f"  {col:8s}: mean={s.mean()*100:6.3f}%/mo (ann {ann_mean*100:6.2f}%), std={s.std(ddof=1)*100:6.3f}%, t={t_stat:6.3f}, p={p_val:.4f}")

    print("\n=== Factor Correlation Matrix ===")
    corr = factors[["Mkt_RF", "SMB", "HML"]].corr()
    print(corr.round(4))

    reg_df, grs = run_regressions(factors, port_excess)
    print("\n=== OLS Regressions (Newey-West HAC, maxlags=3) ===")
    print(reg_df.round(4).to_string(index=False))
    print(f"\nGRS F-test: F = {grs['grs_f']:.4f}, p-value = {grs['grs_p']:.4f} (T={int(grs['T'])})")

    # Sensitivity on Rf
    sens_results = []
    for rf in RF_ANNUAL_SENSITIVITY:
        f_s, p_s = build_ff3_factors(monthly_stocks, fund_q, vni_ret, rf_annual=rf)
        _, grs_s = run_regressions(f_s, p_s)
        mkt_t, mkt_p = stats.ttest_1samp(f_s["Mkt_RF"].to_numpy(), 0.0)
        sens_results.append({
            "rf_annual": rf,
            "mkt_rf_mean_m": float(f_s["Mkt_RF"].mean()),
            "mkt_rf_p": float(mkt_p),
            "grs_f": grs_s["grs_f"],
            "grs_p": grs_s["grs_p"],
        })

    save_figures(factors, reg_df)

    results_payload = {
        "n_universe": int(n_universe),
        "n_excluded": len(EXCLUDED_SYMBOLS),
        "sample_start": factors.index.min().strftime("%Y-%m-%d"),
        "sample_end": factors.index.max().strftime("%Y-%m-%d"),
        "T": int(len(factors)),
        "factor_stats": factor_stats,
        "factor_corr": corr.to_dict(),
        "regressions": reg_df.to_dict(orient="records"),
        "grs": grs,
        "rf_sensitivity": sens_results,
    }
    (STUDY_DIR / "results.json").write_text(json.dumps(results_payload, indent=2), encoding="utf-8")
    print(f"\nSaved figures to {FIGURES_DIR} and numerical results to {STUDY_DIR / 'results.json'}")


if __name__ == "__main__":
    main()
