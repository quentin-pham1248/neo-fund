# Hướng dẫn kết nối & thiết kế Dashboard Power BI Desktop (VN Solo Fund)

Tài liệu này hướng dẫn chi tiết cách kết nối **Power BI Desktop** trực tiếp vào cơ sở dữ liệu **Supabase PostgreSQL**, nạp các Analytics Views trong schema `analytics`, tạo các **DAX Measures** chuẩn và thiết kế **Dashboard 4 trang** phục vụ theo dõi quỹ cá nhân.

---

## 1. Kết nối Power BI Desktop tới Supabase PostgreSQL

### Bước 1: Lấy thông tin kết nối từ Supabase
1. Đăng nhập vào [Supabase Dashboard](https://supabase.com/dashboard) và chọn project của bạn.
2. Vào **Project Settings** → **Database** → **Connection string**.
3. Chọn tab **URI** hoặc **Session pooler** (khuyên dùng **Session pooler** trên cổng `5432` hoặc `6543` để ổn định IPv4 trên Windows):
   - **Host (Server):** ví dụ `aws-0-ap-southeast-1.pooler.supabase.com` (hoặc `db.<project-ref>.supabase.co` nếu dùng IPv6).
   - **Port:** `5432`
   - **Database:** `postgres`
   - **Username:** `postgres.<project-ref>` (với pooler) hoặc `postgres` (kết nối trực tiếp).
   - **Password:** Mật khẩu database bạn đã đặt khi tạo project.

### Bước 2: Tạo kết nối trong Power BI Desktop
1. Mở **Power BI Desktop** → Chọn **Get data** → **More...**
2. Tìm **PostgreSQL database** → Nhấn **Connect**.
3. Điền thông tin:
   - **Server:** `<host>:<port>` (ví dụ: `aws-0-ap-southeast-1.pooler.supabase.com:5432`)
   - **Database:** `postgres`
   - **Data Connectivity mode:** Chọn **Import** (khuyên dùng để tối ưu tốc độ và đầy đủ tính năng DAX; nhấn Refresh khi cần cập nhật số liệu mới).
4. Ở màn hình xác thực (**Database** tab):
   - Nhập **User name** và **Password**.
   - Nhấn **Connect**.
5. Nếu gặp thông báo mã hóa SSL (*Encryption Support*): Chọn **OK** để kết nối ở chế độ mã hóa hoặc vào **File → Options and settings → Data source settings → Edit Permissions** và bật/tắt *Encrypt connections* phù hợp với chứng chỉ máy trạm.

---

## 2. Nạp các Analytics Views (`analytics.*`)

Trong cửa sổ **Navigator**, mở rộng mục `analytics` và tích chọn các Views sau:

1. `analytics.v_current_holdings` — Danh mục nắm giữ gộp toàn quỹ (bổ sung `core_quantity`, `sat_quantity`, `is_overlapping` đánh dấu mã trùng ở cả 2 sleeve).
2. `analytics.v_holdings_by_sleeve` — Danh mục tách riêng theo từng cặp `(sleeve, symbol)` (`CORE` / `SATELLITE`), kèm `sleeve_weight_pct` và `fund_weight_pct`.
3. `analytics.v_nav_performance` — Lịch sử NAV hàng ngày toàn quỹ, dòng tiền nạp/rút, TWR và so sánh với `VNINDEX`.
4. `analytics.v_sleeve_daily_performance` — Hiệu suất lịch sử hàng ngày tách riêng từng sleeve (`CORE` / `SATELLITE`), đóng góp lợi suất, drawdown và so sánh `VNINDEX` / `FUEVFVND`.
5. `analytics.v_layer_attribution` — Bảng phân lớp 1 dòng/ngày: `total_twr`, `core_twr`, `sat_twr`, `vnindex_cum`, `fuevfvnd_cum`, `core_vs_vnindex`, `core_vs_fuevfvnd`, `satellite_value_add_twr` (`total_twr - core_twr`).
6. `analytics.v_portfolio_compliance` — Kiểm tra tuân thủ tỷ lệ `40:60` (`core_pct`, `satellite_sleeve_pct`), `bank_pct` / `max_single_satellite_pct` (chỉ áp cho `SATELLITE`), `total_bank_pct` (tham khảo) và cờ `rebalance_needed`.
7. `analytics.v_agent_signal_board` — Bảng tín hiệu định lượng từ `analyzer` (MA20/50/200, RSI-14, Volume Ratio, 52W High/Low, P/E, P/B, ROE, điểm tổng hợp 0–100, nhãn `BULLISH` / `NEUTRAL` / `BEARISH`).

Nhấn **Load** (hoặc **Transform Data** nếu cần kiểm tra lại kiểu dữ liệu ngày tháng `Date` và số thập phân `Decimal Number` trong Power Query).

> [!TIP]
> Nên tạo thêm một bảng `DimDate` (Calendar Table) bằng DAX hoặc Power Query và nối quan hệ `1 - *` tới cột ngày của `v_nav_performance` để dùng các hàm Time Intelligence (MTD, YTD, YoY).

---

## 3. Các DAX Measures gợi ý

Tạo một bảng trống tên `_Measures` (Enter Data → Load) để gom toàn bộ các Measures vào một chỗ cho gọn:

```dax
// 1. Tổng NAV hiện tại (lấy ngày mới nhất trong v_nav_performance)
Latest NAV = 
VAR MaxDate = MAX('analytics v_nav_performance'[nav_date])
RETURN
CALCULATE(
    SUM('analytics v_nav_performance'[total_nav]),
    'analytics v_nav_performance'[nav_date] = MaxDate
)

// 2. Tổng Tiền mặt hiện tại
Latest Cash = 
VAR MaxDate = MAX('analytics v_nav_performance'[nav_date])
RETURN
CALCULATE(
    SUM('analytics v_nav_performance'[cash_balance]),
    'analytics v_nav_performance'[nav_date] = MaxDate
)

// 3. Tỷ trọng Tiền mặt (%)
Cash Weight % = 
DIVIDE([Latest Cash], [Latest NAV], 0)

// 4. Tổng Giá trị Cổ phiếu đang nắm giữ
Total Equity Value = 
SUM('analytics v_current_holdings'[market_value])

// 5. Tổng Lãi/Lỗ chưa thực hiện (Unrealized PnL)
Total Unrealized PnL = 
SUM('analytics v_current_holdings'[unrealized_pnl])

// 6. Tỷ suất Lãi/Lỗ chưa thực hiện (%)
Total Unrealized PnL % = 
DIVIDE(
    [Total Unrealized PnL],
    SUMX(
        'analytics v_current_holdings',
        'analytics v_current_holdings'[net_quantity] * 'analytics v_current_holdings'[avg_cost]
    ),
    0
)

// 7. Tăng trưởng TWR lũy kế (Cumulative TWR %)
Cumulative TWR % = 
VAR MaxDate = MAX('analytics v_nav_performance'[nav_date])
RETURN
CALCULATE(
    MAX('analytics v_nav_performance'[twr_cumulative]),
    'analytics v_nav_performance'[nav_date] = MaxDate
)

// 8. Tăng trưởng VNINDEX lũy kế (%)
VNINDEX Return % = 
VAR MaxDate = MAX('analytics v_nav_performance'[nav_date])
RETURN
CALCULATE(
    MAX('analytics v_nav_performance'[vnindex_cumulative_return]),
    'analytics v_nav_performance'[nav_date] = MaxDate
)

// 9. Mức sụt giảm tối đa (Max Drawdown %)
Max Drawdown % = 
MIN('analytics v_nav_performance'[drawdown_pct])

// 10. Số lượng mã có tín hiệu BULLISH
Bullish Signals Count = 
CALCULATE(
    COUNTROWS('analytics v_agent_signal_board'),
    'analytics v_agent_signal_board'[signal] = "BULLISH"
)

// 11. TWR lũy kế riêng cấu phần CORE (%)
Core TWR % =
VAR MaxDate = MAX('analytics v_layer_attribution'[nav_date])
RETURN
CALCULATE(
    MAX('analytics v_layer_attribution'[core_twr]),
    'analytics v_layer_attribution'[nav_date] = MaxDate
)

// 12. TWR lũy kế riêng cấu phần SATELLITE (%)
Satellite TWR % =
VAR MaxDate = MAX('analytics v_layer_attribution'[nav_date])
RETURN
CALCULATE(
    MAX('analytics v_layer_attribution'[sat_twr]),
    'analytics v_layer_attribution'[nav_date] = MaxDate
)

// 13. Hiệu quả tăng thêm của SATELLITE (Total TWR - Core TWR)
Satellite Value-Add % =
VAR MaxDate = MAX('analytics v_layer_attribution'[nav_date])
RETURN
CALCULATE(
    MAX('analytics v_layer_attribution'[satellite_value_add_twr]),
    'analytics v_layer_attribution'[nav_date] = MaxDate
)

// 14. Core vs shadow benchmark FUEVFVND (%)
Core vs FUEVFVND % =
VAR MaxDate = MAX('analytics v_layer_attribution'[nav_date])
RETURN
CALCULATE(
    MAX('analytics v_layer_attribution'[core_vs_fuevfvnd]),
    'analytics v_layer_attribution'[nav_date] = MaxDate
)
```

> [!NOTE]
> Tên cột trong các công thức DAX trên khớp trực tiếp với định nghĩa trong `supabase/migrations/002_analytics_views.sql`.

---

## 4. Thiết kế bố cục Dashboard 4 trang

### Trang 1: Tổng quan Quỹ & Hiệu suất NAV (Fund Overview)
- **KPI Cards (hàng trên cùng):** `Latest NAV`, `Cumulative TWR %`, `VNINDEX Return %`, `Max Drawdown %`, `Total Unrealized PnL`, `Cash Weight %`.
- **Line Chart (chính):** Đường tăng trưởng NAV theo thời gian (`nav_date` trên trục X, `total_nav` trên trục Y).
- **Area / Line Chart (so sánh):** So sánh tăng trưởng lũy kế `twr_cumulative` của Quỹ với `vnindex_cumulative_return` của `VNINDEX`.
- **Slicer:** Bộ lọc khoảng thời gian (`nav_date` Relative Date / Between).

### Trang 2: Danh mục Nắm giữ Hiện tại (Current Holdings)
- **Treemap hoặc Donut Chart:** Cơ cấu tỷ trọng danh mục theo từng mã cổ phiếu (`symbol` và `market_value` / `equity_weight_pct`).
- **Bar Chart (ngang):** Lãi/Lỗ chưa thực hiện (`unrealized_pnl`) theo từng mã — tô màu Xanh cho lãi, Đỏ cho lỗ (Conditional Formatting).
- **Matrix / Table chi tiết:** Hiển thị đầy đủ: `symbol`, `name`, `sector`, `net_quantity`, `avg_cost`, `last_close`, `market_value`, `unrealized_pnl`, `unrealized_pnl_pct`, `equity_weight_pct`.

### Trang 3: Bảng Tín hiệu Agent (Agent Signal Board)
- **Slicer:** Lọc theo `signal` (`BULLISH`, `NEUTRAL`, `BEARISH`), `is_vn30`, `is_vn100`, `is_watchlist`, `sector`.
- **Scatter Chart (Biểu đồ phân tán):** Trục X = `rsi14`, Trục Y = `score` (0–100), Size = `volume_ratio`, Legend/Color = `signal`. Giúp nhận diện nhanh cổ phiếu điểm cao nhưng chưa quá mua.
- **Table chi tiết (Conditional Formatting):**
  - Cột `score`: Thanh dữ liệu (Data bars) từ 0–100.
  - Cột `signal`: Đổi màu nền (Xanh lá = `BULLISH`, Vàng/Xám = `NEUTRAL`, Đỏ = `BEARISH`).
  - Các cột chỉ báo: `last_close`, `ma20`, `ma50`, `ma200`, `rsi14`, `high_52w`, `low_52w`, `pe`, `pb`, `roe`, `rationale`.

### Trang 4: Phân tích Chuyên sâu & Dòng tiền (Attribution & Cash Flow)
- **Stacked Column Chart:** Biến động Tiền mặt vs Giá trị Cổ phiếu theo thời gian (`cash_balance` + `equity_value`).
- **Column Chart:** Dòng tiền nạp/rút ròng (`net_cash_flow`) và `realized_pnl` theo tháng.
- **Area Chart:** Biểu đồ Drawdown theo thời gian (`drawdown_pct`) để kiểm soát rủi ro danh mục.
- **Card / Text Box:** Nhắc nhở quy tắc kỷ luật giải ngân và kiểm tra luận điểm đầu tư (`reports/theses/`).

---

## 5. Cập nhật dữ liệu tự động

- Dữ liệu trên Supabase được GitHub Actions (`daily_pipeline.yml`) cập nhật tự động lúc **15:30 ICT (Thứ 2 – Thứ 6)** sau giờ đóng cửa thị trường.
- Tại Power BI Desktop, bạn chỉ cần nhấn **Refresh** trên thanh công cụ Home để kéo dữ liệu mới nhất.
- Nếu xuất bản lên **Power BI Service**, bạn có thể cài đặt **Scheduled Refresh** (ví dụ 16:00 ICT hàng ngày) thông qua **On-premises data gateway** (hoặc kết nối cloud trực tiếp tới Supabase).
