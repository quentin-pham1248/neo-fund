"""neo-fund Market Pulse Dashboard (Streamlit, GitHub Light Theme)."""

from __future__ import annotations

from datetime import date, timedelta

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data import (
    load_latest_signals,
    load_market_regime,
    load_prices,
    load_tickers,
    load_volume_profile,
    load_watchlist,
)

# ---------------------------------------------------------------------------
# Page config & GitHub Light Theme CSS (matching web/src/index.css)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="neo-fund · Market Pulse",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

GITHUB_CSS = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

  html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    color: #1f2328;
    background-color: #ffffff;
  }

  .block-container {
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    max-width: 1320px;
  }

  /* Sidebar GitHub subtle surface */
  section[data-testid="stSidebar"] {
    background-color: #f6f8fa;
    border-right: 1px solid #d0d7de;
  }

  /* Top header bar */
  .gh-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 1rem;
    margin-bottom: 1.25rem;
    border-bottom: 1px solid #d0d7de;
  }
  .gh-title {
    font-size: 1.45rem;
    font-weight: 600;
    color: #1f2328;
    margin: 0;
  }
  .gh-subtitle {
    font-size: 0.875rem;
    color: #656d76;
    margin: 0.2rem 0 0 0;
  }
  .gh-badge {
    display: inline-block;
    padding: 0.2rem 0.6rem;
    font-size: 0.75rem;
    font-weight: 600;
    border-radius: 999px;
    border: 1px solid #d0d7de;
    background: #f6f8fa;
    color: #1f2328;
    font-family: 'JetBrains Mono', monospace;
  }
  .gh-badge-on {
    background: #dafbe1;
    border-color: #4ac26b;
    color: #1a7f37;
  }
  .gh-badge-off {
    background: #ffebe9;
    border-color: #ff8182;
    color: #cf222e;
  }
  .gh-badge-neutral {
    background: #fff8c5;
    border-color: #d4a72c;
    color: #9a6700;
  }

  /* KPI cards */
  div[data-testid="stMetric"] {
    background-color: #f6f8fa;
    border: 1px solid #d0d7de;
    border-radius: 6px;
    padding: 0.85rem 1rem;
  }
  div[data-testid="stMetricLabel"] {
    font-size: 0.78rem;
    font-weight: 600;
    color: #656d76;
  }
  div[data-testid="stMetricValue"] {
    font-size: 1.35rem;
    font-weight: 600;
    color: #1f2328;
    font-variant-numeric: tabular-nums;
  }

  /* Tabs styled like GitHub underline nav */
  button[data-baseweb="tab"] {
    font-size: 0.875rem;
    font-weight: 500;
    color: #656d76;
    padding: 0.5rem 0.9rem;
  }
  button[data-baseweb="tab"][aria-selected="true"] {
    color: #1f2328;
    font-weight: 600;
    border-bottom-color: #fd8c73 !important;
  }

  /* Custom scrollbar */
  ::-webkit-scrollbar { width: 6px; height: 6px; }
  ::-webkit-scrollbar-track { background: #f6f8fa; }
  ::-webkit-scrollbar-thumb { background: #d0d7de; border-radius: 3px; }
  ::-webkit-scrollbar-thumb:hover { background: #afb8c1; }
</style>
"""
st.markdown(GITHUB_CSS, unsafe_allow_html=True)

DEFAULT_START_DATE = date(2026, 12, 21)

PLOTLY_LAYOUT = dict(
    template="plotly_white",
    font=dict(family="Inter, sans-serif", color="#1f2328", size=12),
    paper_bgcolor="#ffffff",
    plot_bgcolor="#ffffff",
    margin=dict(l=12, r=12, t=36, b=12),
    xaxis=dict(gridcolor="#eaeef2", linecolor="#d0d7de"),
    yaxis=dict(gridcolor="#eaeef2", linecolor="#d0d7de"),
    hovermode="x unified",
)


def fmt_pct(val: float | None, decimals: int = 2) -> str:
    if val is None or pd.isna(val):
        return "—"
    return f"{val:+.{decimals}f}%"


def compute_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Compute period return from first to last close in the filtered window."""
    if prices.empty:
        return pd.DataFrame()
    grouped = prices.sort_values("trade_date").groupby("symbol", as_index=False)
    summary = grouped.agg(
        first_date=("trade_date", "first"),
        last_date=("trade_date", "last"),
        start_close=("close", "first"),
        last_close=("close", "last"),
        avg_volume=("volume", "mean"),
        total_value=("value", "sum"),
        sessions=("trade_date", "count"),
    )
    summary["pct_change"] = (
        (summary["last_close"] - summary["start_close"])
        / summary["start_close"].replace(0, pd.NA)
        * 100.0
    )
    return summary


# ---------------------------------------------------------------------------
# Sidebar Controls
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### neo-fund · Bộ lọc")
    start_date = st.date_input(
        "Ngày bắt đầu theo dõi",
        value=DEFAULT_START_DATE,
        help="Mặc định bắt đầu từ 21/12/2026.",
    )
    universe = st.selectbox(
        "Nhóm cổ phiếu",
        options=["VN100", "VN30", "Watchlist", "Tất cả"],
        index=0,
    )
    chart_lookback = st.selectbox(
        "Khung nến chi tiết mã",
        options=["Từ ngày bắt đầu", "30 ngày gần nhất", "90 ngày gần nhất", "180 ngày gần nhất"],
        index=2,
    )
    st.divider()
    if st.button("Làm mới dữ liệu Supabase", use_container_width=True):
        st.cache_data.clear()
        st.rerun()
    st.caption("Theme: GitHub Light · Dữ liệu: Supabase PostgreSQL")

# ---------------------------------------------------------------------------
# Load Data
# ---------------------------------------------------------------------------
try:
    tickers_df = load_tickers()
    regime_df = load_market_regime(limit=12)
    watchlist_df = load_watchlist()
    prices_df = load_prices(start_date=start_date)
    signals_df = load_latest_signals(since_date=start_date)
except Exception as exc:
    st.error(f"Không thể kết nối Supabase: {exc}")
    st.stop()

# Header
latest_regime = regime_df.iloc[0] if not regime_df.empty else None
regime_text = str(latest_regime["regime"]) if latest_regime is not None else "N/A"
badge_class = (
    "gh-badge-on"
    if regime_text == "RISK_ON"
    else "gh-badge-off"
    if regime_text == "RISK_OFF"
    else "gh-badge-neutral"
)
last_data_date = (
    prices_df["trade_date"].max().strftime("%d/%m/%Y") if not prices_df.empty else "—"
)

st.markdown(
    f"""
    <div class="gh-header">
      <div>
        <h1 class="gh-title">neo-fund · Theo dõi Diễn biến Thị trường</h1>
        <p class="gh-subtitle">
          Từ ngày <strong>{start_date.strftime('%d/%m/%Y')}</strong> · Cập nhật gần nhất: <strong>{last_data_date}</strong> · Nguồn: Supabase
        </p>
      </div>
      <div>
        <span class="gh-badge {badge_class}">REGIME: {regime_text}</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if prices_df.empty:
    st.warning(
        f"Chưa có dữ liệu giá trong `market_prices_daily` từ ngày {start_date.strftime('%d/%m/%Y')}. "
        "Hãy chọn ngày bắt đầu sớm hơn hoặc chạy `fund run-daily` để đồng bộ dữ liệu."
    )
    st.stop()

# Merge metadata
merged_prices = prices_df.merge(
    tickers_df[
        ["symbol", "name", "exchange", "sector", "industry", "is_vn30", "is_vn100", "is_watchlist", "is_benchmark"]
    ],
    on="symbol",
    how="left",
)
returns_df = compute_returns(merged_prices).merge(
    tickers_df[
        ["symbol", "name", "sector", "is_vn30", "is_vn100", "is_watchlist", "is_benchmark"]
    ],
    on="symbol",
    how="left",
)

# Filter universe for stocks (exclude benchmarks in stock rankings)
stock_mask = ~returns_df["is_benchmark"].fillna(False)
if universe == "VN30":
    stock_mask &= returns_df["is_vn30"].fillna(False)
elif universe == "VN100":
    stock_mask &= returns_df["is_vn100"].fillna(False)
elif universe == "Watchlist":
    wl_syms = set(watchlist_df["symbol"].tolist()) if not watchlist_df.empty else set()
    stock_mask &= returns_df["is_watchlist"].fillna(False) | returns_df["symbol"].isin(wl_syms)

filtered_returns = returns_df[stock_mask].copy()

# ---------------------------------------------------------------------------
# KPI Strip
# ---------------------------------------------------------------------------
def get_index_kpi(sym: str) -> tuple[str, str]:
    sub = returns_df[returns_df["symbol"] == sym]
    if sub.empty:
        return "—", "—"
    r = sub.iloc[0]
    return f"{r['last_close']:,.2f}", fmt_pct(r["pct_change"])

vni_val, vni_chg = get_index_kpi("VNINDEX")
vn30_val, vn30_chg = get_index_kpi("VN30")

advancers = int((filtered_returns["pct_change"] > 0).sum())
decliners = int((filtered_returns["pct_change"] < 0).sum())
unchanged = int((filtered_returns["pct_change"] == 0).sum())

dist_days = int(latest_regime["distribution_days"]) if latest_regime is not None and pd.notna(latest_regime["distribution_days"]) else None
breadth_ma50 = float(latest_regime["breadth_pct_above_ma50"]) if latest_regime is not None and pd.notna(latest_regime["breadth_pct_above_ma50"]) else None

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("VNINDEX", vni_val, vni_chg)
k2.metric("VN30", vn30_val, vn30_chg)
k3.metric("Độ rộng (Tăng / Giảm)", f"{advancers} / {decliners}", f"{unchanged} đứng giá")
k4.metric("Phiên phân phối", f"{dist_days}" if dist_days is not None else "—")
k5.metric(
    "Breadth > MA50",
    f"{breadth_ma50:.1f}%" if breadth_ma50 is not None else "—",
)

st.write("")

# ---------------------------------------------------------------------------
# Main Tabs
# ---------------------------------------------------------------------------
tab_overview, tab_sector, tab_signals, tab_ticker = st.tabs(
    [
        "Tổng quan Thị trường",
        "Nhóm ngành & Xếp hạng",
        "Tín hiệu & Định giá",
        "Chi tiết Mã & Volume Profile",
    ]
)

with tab_overview:
    benchmarks = ["VNINDEX", "VN30"]
    bench_df = merged_prices[merged_prices["symbol"].isin(benchmarks)].copy()
    if not bench_df.empty:
        bench_df = bench_df.sort_values(["symbol", "trade_date"])
        bench_df["norm_pct"] = bench_df.groupby("symbol")["close"].transform(
            lambda s: (s / s.iloc[0] - 1.0) * 100.0 if s.iloc[0] else 0.0
        )

        col_l, col_r = st.columns([2, 1])
        with col_l:
            fig_idx = px.line(
                bench_df,
                x="trade_date",
                y="norm_pct",
                color="symbol",
                title=f"Diễn biến VNINDEX & VN30 (% thay đổi từ {start_date.strftime('%d/%m/%Y')})",
                color_discrete_map={"VNINDEX": "#0969da", "VN30": "#1a7f37"},
                markers=True,
                labels={"trade_date": "Ngày", "norm_pct": "Thay đổi (%)", "symbol": "Chỉ số"},
            )
            fig_idx.add_hline(y=0, line_dash="dash", line_color="#8c959f", line_width=1)
            fig_idx.update_layout(**PLOTLY_LAYOUT, height=360)
            st.plotly_chart(fig_idx, use_container_width=True)

        with col_r:
            st.markdown("##### Lịch sử Market Regime")
            if not regime_df.empty:
                disp_regime = regime_df[
                    ["week_id", "as_of_date", "regime", "distribution_days", "breadth_pct_above_ma50"]
                ].copy()
                disp_regime["as_of_date"] = disp_regime["as_of_date"].dt.strftime("%d/%m/%Y")
                st.dataframe(
                    disp_regime,
                    hide_index=True,
                    use_container_width=True,
                    height=315,
                    column_config={
                        "week_id": "Tuần",
                        "as_of_date": "Ngày",
                        "regime": "Regime",
                        "distribution_days": "Phân phối",
                        "breadth_pct_above_ma50": st.column_config.NumberColumn(">MA50 (%)", format="%.1f%%"),
                    },
                )
            else:
                st.info("Chưa có dữ liệu trong `market_regime_weekly`.")

        # Thanh khoản VNINDEX
        vni_vol = bench_df[bench_df["symbol"] == "VNINDEX"].copy()
        if not vni_vol.empty:
            fig_vol = px.bar(
                vni_vol,
                x="trade_date",
                y="volume",
                title="Khối lượng khớp lệnh VNINDEX",
                color_discrete_sequence=["#54aeff"],
                labels={"trade_date": "Ngày", "volume": "Khối lượng"},
            )
            fig_vol.update_layout(**PLOTLY_LAYOUT, height=240)
            st.plotly_chart(fig_vol, use_container_width=True)
    else:
        st.info("Không tìm thấy dữ liệu chỉ số `VNINDEX` / `VN30` trong khoảng thời gian đã chọn.")

with tab_sector:
    if filtered_returns.empty:
        st.info("Không có dữ liệu cổ phiếu cho bộ lọc hiện tại.")
    else:
        sector_df = (
            filtered_returns.dropna(subset=["sector"])
            .groupby("sector", as_index=False)
            .agg(
                stocks=("symbol", "count"),
                avg_pct=("pct_change", "mean"),
                total_value=("total_value", "sum"),
            )
            .sort_values("avg_pct", ascending=True)
        )
        if not sector_df.empty:
            sector_df["color"] = sector_df["avg_pct"].apply(
                lambda x: "#1a7f37" if x >= 0 else "#cf222e"
            )
            fig_sec = go.Figure(
                go.Bar(
                    x=sector_df["avg_pct"],
                    y=sector_df["sector"],
                    orientation="h",
                    marker_color=sector_df["color"],
                    text=sector_df["avg_pct"].map(lambda v: f"{v:+.2f}%"),
                    textposition="outside",
                )
            )
            fig_sec.update_layout(
                **PLOTLY_LAYOUT,
                title=f"Hiệu suất trung bình theo Ngành ({universe}, từ {start_date.strftime('%d/%m/%Y')})",
                height=max(320, len(sector_df) * 28),
                xaxis_title="Thay đổi (%)",
                yaxis_title="",
            )
            st.plotly_chart(fig_sec, use_container_width=True)

        c1, c2 = st.columns(2)
        cols_show = ["symbol", "sector", "last_close", "pct_change", "avg_volume"]
        col_cfg = {
            "symbol": "Mã",
            "sector": "Ngành",
            "last_close": st.column_config.NumberColumn("Giá đóng cửa", format="%.2f"),
            "pct_change": st.column_config.NumberColumn("% Thay đổi", format="%+.2f%%"),
            "avg_volume": st.column_config.NumberColumn("KL TB/phiên", format="%,.0f"),
        }
        with c1:
            st.markdown(f"##### Top 10 Tăng mạnh ({universe})")
            top_gainers = filtered_returns.sort_values("pct_change", ascending=False).head(10)
            st.dataframe(top_gainers[cols_show], hide_index=True, use_container_width=True, column_config=col_cfg)
        with c2:
            st.markdown(f"##### Top 10 Giảm mạnh ({universe})")
            top_losers = filtered_returns.sort_values("pct_change", ascending=True).head(10)
            st.dataframe(top_losers[cols_show], hide_index=True, use_container_width=True, column_config=col_cfg)

with tab_signals:
    if signals_df.empty:
        st.info("Chưa có dữ liệu trong `agent_signals` gần ngày đã chọn.")
    else:
        sig_merged = signals_df.merge(
            tickers_df[["symbol", "sector", "is_vn30", "is_vn100", "is_watchlist"]],
            on="symbol",
            how="left",
        )
        if universe == "VN30":
            sig_merged = sig_merged[sig_merged["is_vn30"].fillna(False)]
        elif universe == "VN100":
            sig_merged = sig_merged[sig_merged["is_vn100"].fillna(False)]
        elif universe == "Watchlist":
            wl_syms = set(watchlist_df["symbol"].tolist()) if not watchlist_df.empty else set()
            sig_merged = sig_merged[
                sig_merged["is_watchlist"].fillna(False) | sig_merged["symbol"].isin(wl_syms)
            ]

        f_col1, f_col2, f_col3 = st.columns([1, 1, 1])
        with f_col1:
            sig_filter = st.multiselect(
                "Lọc tín hiệu",
                options=["BULLISH", "NEUTRAL", "BEARISH"],
                default=["BULLISH", "NEUTRAL", "BEARISH"],
            )
        with f_col2:
            avail_sectors = sorted(sig_merged["sector"].dropna().unique().tolist())
            sector_filter = st.multiselect(
                "Lọc nhóm ngành",
                options=avail_sectors,
                default=[],
                placeholder="Chọn nhóm ngành (để trống = tất cả)...",
            )
        if sector_filter:
            sig_merged = sig_merged[sig_merged["sector"].isin(sector_filter)]
        with f_col3:
            avail_syms = sorted(sig_merged["symbol"].dropna().unique().tolist())
            sym_filter = st.multiselect(
                "Lọc cổ phiếu",
                options=avail_syms,
                default=[],
                placeholder="Chọn mã cổ phiếu (để trống = tất cả)...",
            )
        sig_merged = sig_merged[sig_merged["signal"].isin(sig_filter)]
        if sym_filter:
            sig_merged = sig_merged[sig_merged["symbol"].isin(sym_filter)]
        sig_merged = sig_merged.sort_values("score", ascending=False)

        st.dataframe(
            sig_merged[
                [
                    "symbol",
                    "sector",
                    "signal_date",
                    "signal",
                    "score",
                    "rsi14",
                    "volume_ratio",
                    "pe",
                    "pb",
                    "roe",
                ]
            ],
            hide_index=True,
            use_container_width=True,
            height=480,
            column_config={
                "symbol": "Mã",
                "sector": "Ngành",
                "signal_date": st.column_config.DateColumn("Ngày", format="DD/MM/YYYY"),
                "signal": "Tín hiệu",
                "score": st.column_config.NumberColumn("Điểm", format="%.1f"),
                "rsi14": st.column_config.NumberColumn("RSI14", format="%.1f"),
                "volume_ratio": st.column_config.NumberColumn("Vol Ratio", format="%.2f"),
                "pe": st.column_config.NumberColumn("P/E", format="%.2f"),
                "pb": st.column_config.NumberColumn("P/B", format="%.2f"),
                "roe": st.column_config.NumberColumn("ROE", format="%.2f"),
            },
        )

def compute_volume_profile_from_ohlcv(df: pd.DataFrame, bins: int = 24, value_area_pct: float = 0.70) -> dict[str, float] | None:
    """Compute approximate POC, VAH, VAL from daily OHLCV prices."""
    if df.empty or len(df) < 5:
        return None
    low_min = float(df["low"].min())
    high_max = float(df["high"].max())
    if high_max <= low_min or df["volume"].sum() <= 0:
        return None

    edges = [low_min + (high_max - low_min) * i / bins for i in range(bins + 1)]
    vol_hist = [0.0] * bins
    for _, row in df.iterrows():
        price = float((row["high"] + row["low"] + row["close"]) / 3.0)
        vol = float(row["volume"])
        idx = int((price - low_min) / (high_max - low_min) * bins)
        idx = max(0, min(bins - 1, idx))
        vol_hist[idx] += vol

    total_vol = sum(vol_hist)
    if total_vol <= 0:
        return None

    poc_idx = max(range(bins), key=lambda i: vol_hist[i])
    poc_price = (edges[poc_idx] + edges[poc_idx + 1]) / 2.0

    # Expand Value Area around POC until reaching 70% of total volume
    va_vol = vol_hist[poc_idx]
    lo_idx = hi_idx = poc_idx
    while va_vol / total_vol < value_area_pct and (lo_idx > 0 or hi_idx < bins - 1):
        left_vol = vol_hist[lo_idx - 1] if lo_idx > 0 else -1.0
        right_vol = vol_hist[hi_idx + 1] if hi_idx < bins - 1 else -1.0
        if right_vol >= left_vol:
            hi_idx += 1
            va_vol += vol_hist[hi_idx]
        else:
            lo_idx -= 1
            va_vol += vol_hist[lo_idx]

    return {
        "poc": round(poc_price, 2),
        "vah": round(edges[hi_idx + 1], 2),
        "val": round(edges[lo_idx], 2),
        "lookback_days": len(df),
    }


with tab_ticker:
    all_symbols = sorted(tickers_df["symbol"].unique().tolist()) if not tickers_df.empty else sorted(prices_df["symbol"].unique().tolist())
    default_idx = all_symbols.index("VNINDEX") if "VNINDEX" in all_symbols else 0
    selected_symbol = st.selectbox("Chọn mã cổ phiếu / chỉ số", options=all_symbols, index=default_idx)

    if chart_lookback == "Từ ngày bắt đầu":
        detail_start = start_date
    elif chart_lookback == "30 ngày gần nhất":
        detail_start = date.today() - timedelta(days=30)
    elif chart_lookback == "90 ngày gần nhất":
        detail_start = date.today() - timedelta(days=90)
    else:
        detail_start = date.today() - timedelta(days=180)

    sym_prices = load_prices(start_date=detail_start, symbols=[selected_symbol])
    vp_df = load_volume_profile(selected_symbol, limit=3)

    if sym_prices.empty:
        st.info(f"Không có dữ liệu giá cho `{selected_symbol}` từ {detail_start.strftime('%d/%m/%Y')}.")
    else:
        fig_candle = go.Figure(
            data=[
                go.Candlestick(
                    x=sym_prices["trade_date"],
                    open=sym_prices["open"],
                    high=sym_prices["high"],
                    low=sym_prices["low"],
                    close=sym_prices["close"],
                    increasing_line_color="#1a7f37",
                    decreasing_line_color="#cf222e",
                    name=selected_symbol,
                )
            ]
        )
        # Overlay MA20 / MA50 if enough rows
        if len(sym_prices) >= 20:
            fig_candle.add_trace(
                go.Scatter(
                    x=sym_prices["trade_date"],
                    y=sym_prices["close"].rolling(20).mean(),
                    mode="lines",
                    name="MA20",
                    line=dict(color="#0969da", width=1.5),
                )
            )
        if len(sym_prices) >= 50:
            fig_candle.add_trace(
                go.Scatter(
                    x=sym_prices["trade_date"],
                    y=sym_prices["close"].rolling(50).mean(),
                    mode="lines",
                    name="MA50",
                    line=dict(color="#bf8700", width=1.5),
                )
            )

        # Overlay Volume Profile levels (prefer Supabase, fallback to OHLCV calculation)
        vp_source = None
        vp_levels = None
        if not vp_df.empty:
            vp = vp_df.iloc[0]
            vp_levels = {
                "poc": float(vp["poc"]),
                "vah": float(vp["vah"]),
                "val": float(vp["val"]),
                "lookback_days": int(vp["lookback_days"]),
            }
            vp_source = "Supabase (`stock_volume_profile`)"
        else:
            vp_levels = compute_volume_profile_from_ohlcv(sym_prices)
            if vp_levels is not None:
                vp_source = f"Tính nhanh từ {vp_levels['lookback_days']} phiên OHLCV (bảng `stock_volume_profile` đang trống)"

        if vp_levels is not None:
            fig_candle.add_hline(
                y=vp_levels["poc"],
                line_dash="dot",
                line_color="#8250df",
                line_width=1.8,
                annotation_text=f"POC {vp_levels['poc']:.2f}",
                annotation_position="top left",
            )
            fig_candle.add_hline(
                y=vp_levels["vah"],
                line_dash="dash",
                line_color="#656d76",
                line_width=1.2,
                annotation_text=f"VAH {vp_levels['vah']:.2f}",
                annotation_position="top right",
            )
            fig_candle.add_hline(
                y=vp_levels["val"],
                line_dash="dash",
                line_color="#656d76",
                line_width=1.2,
                annotation_text=f"VAL {vp_levels['val']:.2f}",
                annotation_position="bottom right",
            )

        fig_candle.update_layout(
            **PLOTLY_LAYOUT,
            title=f"Biểu đồ nến {selected_symbol}",
            height=460,
            xaxis_rangeslider_visible=False,
        )
        st.plotly_chart(fig_candle, use_container_width=True)

        if vp_levels is not None:
            vp1, vp2, vp3 = st.columns(3)
            vp1.metric("POC (Point of Control)", f"{vp_levels['poc']:,.2f}")
            vp2.metric("VAH (Value Area High)", f"{vp_levels['vah']:,.2f}")
            vp3.metric("VAL (Value Area Low)", f"{vp_levels['val']:,.2f}")
            st.caption(f"Nguồn Volume Profile: {vp_source}")

        if not vp_df.empty:
            st.markdown("##### Volume Profile gần nhất (Supabase)")
            st.dataframe(
                vp_df,
                hide_index=True,
                use_container_width=True,
                column_config={
                    "symbol": "Mã",
                    "as_of_date": st.column_config.DateColumn("Ngày", format="DD/MM/YYYY"),
                    "lookback_days": "Lookback (phiên)",
                    "poc": st.column_config.NumberColumn("POC", format="%.2f"),
                    "vah": st.column_config.NumberColumn("VAH", format="%.2f"),
                    "val": st.column_config.NumberColumn("VAL", format="%.2f"),
                },
            )
