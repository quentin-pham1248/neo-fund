# DOC-04: Kiến trúc Hệ thống & Cơ sở Dữ liệu — neo-fund

## 1. Hạ tầng Công nghệ
- **Ngôn ngữ & Runtime:** Python `>= 3.11` (Typer CLI `fund`, Pandas, Pydantic Settings, httpx, Rich).
- **Nguồn dữ liệu thị trường:** Vietcap IQ / VCI (`VietcapProvider`) và bộ dữ liệu giả lập kiểm thử (`MockMarketDataProvider`).
- **Cơ sở dữ liệu:** **Supabase PostgreSQL** (truy cập qua `supabase-py`, `psycopg` và MCP `supabase_mcp`).
- **Tự động hóa & Trực quan hóa:** **GitHub Actions** (`daily_pipeline.yml`, `weekly_report.yml`, `funds_sync.yml` mỗi 4 tuần, `fundamentals_sync.yml` mỗi 12 tuần bắt đầu `2027-02-07`) và **Power BI Desktop** (kết nối schema `analytics`).
- **Cấu hình & Lưu trữ:** Thư mục `config/` chứa `core_basket.json` (`CORE_DIAMOND10_HPG_EW`). **Không commit file CSV giao dịch hay hiệu suất lên GitHub** — toàn bộ dữ liệu giao dịch và NAV được lưu trên Supabase.

---

## 2. Luồng Dữ liệu & Tách biệt 2 Tầng

```mermaid
flowchart LR
    VCI["Vietcap / VCI API"] -->|"DataCollector (Python)"| SB[("Supabase PostgreSQL")]
    SB -->|"MarketAnalyzer & NavCalculator"| SB_CALC[("Supabase: Signals, NAV, Regime, VP")]
    SB_CALC -->|"ReportGenerator (Template)"| RPT["reports/ (Markdown)"]
    SB_CALC -->|"analytics.* Views"| PBI["Power BI Desktop"]
    SB_CALC -->|"Chỉ đọc"| AGENTS["Tầng 2: 4 AI Agents"]
    RPT -->|"Chỉ đọc"| AGENTS
    AGENTS -->|"Decision Memo & Báo cáo Tuần"| USER["Fund Principal (Quyết định cuối)"]
```

---

## 3. Từ điển Dữ liệu (Supabase Schema)

### 3.1. Các Bảng & Views Hiện có (Migrations `001` – `005`)

| Tên đối tượng | Schema | Vai trò trong hệ thống |
| :--- | :--- | :--- |
| `market_tickers` | `public` | Danh mục mã chứng khoán (`VNINDEX`, `VN30`, `VN100`), sàn niêm yết, ngành. |
| `market_prices_daily` | `public` | Dữ liệu giá OHLCV hàng ngày (phục vụ tính MA, RSI, VSA và Volume Profile). |
| `financial_fundamentals` | `public` | Dữ liệu Báo cáo Tài chính quý/năm (Doanh thu, LNST, VCSH, Nợ, CFO...). |
| `financial_metrics` | `public` | Các chỉ số tài chính mở rộng từ Vietcap (`ROE`, `ROA`, `P/E`, `P/B`...). |
| `agent_signals` | `public` | Kết quả chấm điểm định lượng hàng ngày của `MarketAnalyzer`. |
| `cash_transactions` | `public` | Sổ cái nạp / rút tiền mặt của quỹ. |
| `trade_ledger` | `public` | Sổ cái giao dịch mua / bán cổ phiếu (giá, khối lượng, phí, thuế bán 0.1%). |
| `portfolio_daily_nav` | `public` | Lịch sử NAV, tiền mặt, giá trị cổ phiếu và TWR lũy kế hàng ngày. |
| `v_current_holdings` | `analytics` | Danh mục đang nắm giữ hiện tại, giá vốn bình quân và lãi/lỗ chưa thực hiện. |
| `v_nav_performance` | `analytics` | Lịch sử hiệu suất NAV, TWR, Drawdown và so sánh với `VNINDEX`. |
| `v_agent_signal_board` | `analytics` | Bảng tổng hợp tín hiệu kỹ thuật & cơ bản mới nhất cho từng mã. |

### 3.2. Các Bảng & Views Layer 1 (Migrations `006` & `009`)

| Tên đối tượng | Vai trò & Trường dữ liệu trọng yếu |
| :--- | :--- |
| `public.watchlist` | Quản lý danh sách mã được phép giao dịch (`symbol`, `group_type`: `CORE`/`BANK`/`SATELLITE`, `thesis_path`, `last_quarterly_review`, `is_active`). |
| `public.market_regime_weekly` | Lưu kết quả Market Regime hàng tuần (`week_id`, `regime`: `RISK_ON`/`NEUTRAL`/`RISK_OFF`, `vsa_signals`, `distribution_days`, `breadth_pct_above_ma50`, `max_margin_allowed`). |
| `public.stock_volume_profile` | Lưu bản đồ cung–cầu theo giá cho `Watchlist` (`symbol`, `as_of_date`, `lookback_days`, `poc`, `vah`, `val`, `hvn_zones`, `lvn_zones`). |
| Mở rộng `portfolio_daily_nav` & `cash_transactions` | Bổ sung hạch toán Margin: `margin_debt` (dư nợ vay), `daily_margin_interest` (lãi vay ngày, được cộng dồn qua các ngày khi tính NAV), `equity_ratio` (tỷ lệ ký quỹ), `benchmark_vnindex_return`. |
| `analytics.v_portfolio_compliance` | Tự động kiểm tra tuân thủ (đã đồng bộ với Python qua `009_sync_compliance_view.sql`): `core_pct` (`40%`), `bank_pct` (`20%–30%` hoặc `0%` khi `RISK_OFF`), `satellite_pct` (gồm cả `BANK` và `SATELLITE`), `max_single_satellite_pct` (`<= 10%` áp dụng cho cả `BANK` và `SATELLITE`), `margin_pct` (`0%–40%`), `rebalance_needed`. |

### 3.3. Dữ liệu Tham khảo Quỹ Đầu tư Cổ phiếu (Migration `007_institutional_funds.sql`)

| Tên đối tượng | Schema | Vai trò trong hệ thống |
| :--- | :--- | :--- |
| `institutional_funds` | `public` | Danh sách các quỹ đầu tư cổ phiếu & ETF trên Vietcap IQ (đã lọc bỏ quỹ trái phiếu), kèm NAV/đơn vị và ngày cập nhật. |
| `fund_holdings` | `public` | Lịch sử top 10 cổ phiếu nắm giữ lớn nhất theo từng quỹ và từng tháng từ Vietcap IQ `holding/history` (`fund_code`, `symbol`, `report_date`, `weight_pct`, `shares_held`, `market_value`; dữ liệu Vietcap IQ có từ `2024-09` trở đi tùy quỹ). |
| `v_fund_holding_details` | `analytics` | Danh mục nắm giữ kỳ mới nhất theo từng quỹ, đối chiếu trạng thái `in_watchlist` với `public.watchlist`. |
| `v_fund_consensus_holdings` | `analytics` | Tổng hợp số lượng quỹ nắm giữ, tổng giá trị và tỷ trọng bình quân theo từng mã cổ phiếu để hỗ trợ sàng lọc `Watchlist`. |

### 3.4. Sự kiện Doanh nghiệp (Migration `008_corporate_events.sql`)

| Tên đối tượng | Schema | Vai trò trong hệ thống |
| :--- | :--- | :--- |
| `corporate_events` | `public` | Lưu sự kiện doanh nghiệp (`DIV`, `ISS`) theo khóa duy nhất `(symbol, event_code, ex_date)`: ngày GDKHQ (`ex_date`), `record_date`, `execution_date`, `cash_dividend_per_share`, `stock_ratio`, `issue_price`, `raw_json`, trạng thái (`PENDING`/`RECEIVABLE`/`APPLIED`/`IGNORED`). |
| `trade_ledger` (mở rộng) | `public` | Hỗ trợ thêm các loại giao dịch quyền/cổ tức cổ phiếu (`STOCK_DIVIDEND`, `BONUS`, `SPLIT`, `RIGHTS_ISSUE`) và `price >= 0`. |
| `v_current_holdings` (cập nhật) | `analytics` | Tính gộp cổ phiếu nhận từ sự kiện doanh nghiệp vào `net_quantity` và `avg_cost`. |

### 3.5. Phân tách Dual-Sleeve Core-Satellite (Migration `010_core_satellite_sleeves.sql`)

| Tên đối tượng | Schema | Vai trò & Trường dữ liệu trọng yếu |
| :--- | :--- | :--- |
| `core_basket_targets` | `public` | Định nghĩa rổ Core mục tiêu (`basket_id` = `CORE_DIAMOND10_HPG_EW`, `symbol`, `target_weight` = `0.10`, `is_bank`, `effective_from`, `is_active`). Đồng bộ từ `config/core_basket.json` qua `fund sync-core-basket`. |
| `portfolio_sleeve_daily_nav` | `public` | Lịch sử NAV, tiền mặt, cổ phiếu, dòng tiền ròng, lợi suất ngày, `twr_cumulative`, `weight_in_fund_pct`, `contribution_to_fund_return`, `vnindex_close`, `benchmark_vnindex_return`, `fuevfvnd_close`, `benchmark_fuevfvnd_return` tách riêng theo `sleeve` (`CORE` / `SATELLITE`). |
| `trade_ledger` (mở rộng) | `public` | Bổ sung cột `sleeve` (`CORE` / `SATELLITE`, mặc định `SATELLITE`) + index theo `(sleeve, trade_date, symbol)`. Cho phép cùng 1 mã tồn tại độc lập ở cả 2 sleeve. |
| `cash_transactions` (mở rộng) | `public` | Bổ sung cột `sleeve` (`CORE` / `SATELLITE`, mặc định `SATELLITE`) và mở rộng `tx_type` thêm `INTERNAL_TRANSFER_IN` / `INTERNAL_TRANSFER_OUT` (trung lập với TWR toàn quỹ và từng sleeve). |
| `v_holdings_by_sleeve` | `analytics` | Vị thế cổ phiếu hiện tại tách riêng theo `(sleeve, symbol)` kèm `sleeve_weight_pct` và `fund_weight_pct`. |
| `v_current_holdings` (cập nhật) | `analytics` | Giữ nguyên các cột cũ, bổ sung `core_quantity`, `sat_quantity`, `is_overlapping` để thấy phơi nhiễm gộp. |
| `v_sleeve_daily_performance` | `analytics` | Hiệu suất lịch sử hàng ngày từng sleeve (`CORE` / `SATELLITE`) kèm đóng góp lợi suất và so sánh `VNINDEX` / `FUEVFVND`. |
| `v_layer_attribution` | `analytics` | 1 dòng/ngày tổng hợp phân lớp hiệu quả: `total_twr`, `core_twr`, `sat_twr`, `vnindex_cum`, `fuevfvnd_cum`, `core_vs_vnindex`, `core_vs_fuevfvnd`, `satellite_value_add_twr` (`total_twr - core_twr`). |
| `v_portfolio_compliance` (cập nhật) | `analytics` | Xác định `CORE` theo `sleeve = 'CORE'` (không hardcode `FUEVFVND`); kiểm soát tỷ lệ `40:60` (cảnh báo khi lệch `>= 5%`); **trần 10%/mã và `RISK_OFF` bank=0% chỉ áp dụng cho `SATELLITE`**; bổ sung `total_bank_pct` để tham khảo. |

### 3.6. Chân dung Hành vi Cổ phiếu Pure P&V (Migration `011_stock_profiles.sql`)

| Tên đối tượng | Schema | Vai trò & Trường dữ liệu trọng yếu |
| :--- | :--- | :--- |
| `stock_profiles_daily` | `public` | Lưu hồ sơ hành vi giá & khối lượng thuần túy (`OHLCV`) theo tuần/ngày (`symbol`, `profile_date`, `peer_group`, `market_regime`, `behavioral_cluster`, `regime_shift_alert`, cửa sổ kép `250d`/`20d`, `adtv`, `amihud`, `cv_log_vol`, `vol_autocorr_1_5`, `spike_concentration`, `limit_up_down_ratio`, `shadow_ratio`, `gap_frequency`, `up_down_vol_ratio`, `vol_comovement_idx`, `rs_sector`, `liquidity_share`, `beta_idx`, `beta_sec_ortho`, `up_capture`, `down_capture`, `residual_std`, `percentile_ranks`, `metadata` chứa `volatility_tag`, `realized_vol_ratio`, `shift_triggers`). |
| `v_stock_profiles_latest` | `analytics` | Bản ghi `stock_profiles_daily` mới nhất theo từng mã (`DISTINCT ON (symbol)`). |

---

## 4. Lưu ý Kỹ thuật API Vietcap IQ (`/events`)

Khi trích xuất dữ liệu sự kiện doanh nghiệp từ endpoint `GET https://iq.vietcap.com.vn/api/iq-insight-service/v1/events`:

1. **Tham số ngày bắt buộc (`fromDate`, `toDate`):** Endpoint yêu cầu truyền cả `fromDate` và `toDate` (định dạng `YYYY-MM-DD` hoặc `YYYYMMDD`). Nếu bỏ trống sẽ trả lỗi `400` (`code: 202`, `exception: "Invalid datetime"`).
2. **Ánh xạ tên trường JSON thực tế:** Payload trả về trong `data.content[]` sử dụng các khóa:
   - `exrightDate` (chữ `r` viết thường) cho ngày giao dịch không hưởng quyền (`ex_date`).
   - `eventTitleVi` / `eventTitleEn` / `eventNameVi` cho tên sự kiện (`event_name`).
   - `valuePerShare` cho cổ tức tiền mặt (`cash_dividend_per_share` khi `eventCode = 'DIV'`).
   - `exerciseRatio` cho tỷ lệ phát hành (`stock_ratio` khi `eventCode = 'ISS'`; lưu ý bản ghi `DIV` cũng có thể kèm `exerciseRatio` là tỷ lệ % mệnh giá nên cần tách theo `eventCode`).
   - `payoutDate` (tiền mặt) hoặc `listingDate` (cổ phiếu phát hành thêm) cho `execution_date`.
   - Khi chạy `fund sync-events`, cần đảm bảo parser `VietcapProvider.get_corporate_events` ([vietcap_provider.py](../src/fund/providers/vietcap_provider.py)) hỗ trợ đầy đủ các tên trường trên.
3. **Encoding tiếng Việt trên Windows PowerShell 5.1:** Phản hồi HTTP từ Vietcap IQ không khai báo `charset=utf-8` trong header `Content-Type`, khiến `Invoke-RestMethod` mặc định giải mã theo ISO-8859-1 (gây lỗi dấu tiếng Việt). Cần chuyển đổi lại byte `ISO-8859-1` → `UTF-8` trước khi nạp vào PostgreSQL.
4. **Mã ETF & Timeout:** Các mã chứng chỉ quỹ ETF (ví dụ `FUEVFVND`) thường không phát sinh sự kiện doanh nghiệp chuẩn và có thể gây timeout khi gọi `/events`; nên lọc bỏ hoặc xử lý timeout riêng.
