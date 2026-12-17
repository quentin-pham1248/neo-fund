"""Statistical & quantitative performance metrics for research studies."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def annualized_return(returns: pd.Series, periods_per_year: int = 252) -> float:
    """Compute geometric annualized return from periodic simple returns."""
    clean = returns.dropna()
    if clean.empty:
        return 0.0
    total = float((1.0 + clean).prod())
    years = len(clean) / periods_per_year
    if years <= 0 or total <= 0:
        return 0.0
    return float(total ** (1.0 / years) - 1.0)


def annualized_volatility(returns: pd.Series, periods_per_year: int = 252) -> float:
    """Compute annualized standard deviation of periodic returns."""
    clean = returns.dropna()
    if len(clean) < 2:
        return 0.0
    return float(clean.std(ddof=1) * np.sqrt(periods_per_year))


def sharpe_ratio(
    returns: pd.Series,
    risk_free_rate_annual: float = 0.0,
    periods_per_year: int = 252,
) -> float:
    """Compute annualized Sharpe ratio."""
    clean = returns.dropna()
    if len(clean) < 2:
        return 0.0
    rf_per_period = risk_free_rate_annual / periods_per_year
    excess = clean - rf_per_period
    std = float(excess.std(ddof=1))
    if std == 0.0:
        return 0.0
    return float((excess.mean() / std) * np.sqrt(periods_per_year))


def max_drawdown(returns: pd.Series) -> float:
    """Compute maximum peak-to-trough drawdown (negative float, e.g. -0.25)."""
    clean = returns.dropna()
    if clean.empty:
        return 0.0
    wealth = (1.0 + clean).cumprod()
    peak = wealth.cummax()
    dd = wealth / peak - 1.0
    return float(dd.min())


def one_sample_ttest(series: pd.Series, popmean: float = 0.0) -> dict[str, float]:
    """Run two-sided one-sample t-test against popmean."""
    clean = series.dropna()
    if len(clean) < 2:
        return {"n": float(len(clean)), "mean": 0.0, "t_stat": 0.0, "p_value": 1.0}
    t_stat, p_val = stats.ttest_1samp(clean.to_numpy(dtype=float), popmean=popmean)
    return {
        "n": float(len(clean)),
        "mean": float(clean.mean()),
        "t_stat": float(t_stat),
        "p_value": float(p_val),
    }


def information_coefficient(signal: pd.Series, forward_return: pd.Series) -> dict[str, float]:
    """Compute Spearman Rank IC and p-value between signal and forward returns."""
    aligned = pd.concat([signal, forward_return], axis=1).dropna()
    if len(aligned) < 3:
        return {"n": float(len(aligned)), "rank_ic": 0.0, "p_value": 1.0}
    corr, p_val = stats.spearmanr(aligned.iloc[:, 0], aligned.iloc[:, 1])
    return {
        "n": float(len(aligned)),
        "rank_ic": float(corr),
        "p_value": float(p_val),
    }


def summarize_backtest(
    returns: pd.Series,
    risk_free_rate_annual: float = 0.0,
    periods_per_year: int = 252,
) -> dict[str, float]:
    """Return a standard summary dictionary of backtest performance & significance."""
    ttest = one_sample_ttest(returns, popmean=0.0)
    clean = returns.dropna()
    win_rate = float((clean > 0).mean()) if not clean.empty else 0.0
    return {
        "n_periods": float(len(clean)),
        "ann_return": annualized_return(clean, periods_per_year),
        "ann_volatility": annualized_volatility(clean, periods_per_year),
        "sharpe": sharpe_ratio(clean, risk_free_rate_annual, periods_per_year),
        "max_drawdown": max_drawdown(clean),
        "win_rate": win_rate,
        "t_stat": ttest["t_stat"],
        "p_value": ttest["p_value"],
    }
