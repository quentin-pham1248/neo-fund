# DOC-05: Danh mục & Quy chuẩn Hệ thống Báo cáo — neo-fund

Tài liệu này quy định danh sách chính thức các báo cáo phục vụ vận hành và ra quyết định của **neo-fund**. *(Lưu ý: Các mẫu biểu/file báo cáo mẫu sẽ được triển khai ở giai đoạn tiếp theo sau khi hoàn thiện hệ thống).*

---

## 1. Danh mục Báo cáo Chính thức

| Mã báo cáo | Tên báo cáo | Tần suất | Đơn vị soạn thảo | Nguồn dữ liệu chính | Nơi lưu trữ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-D01** | **Báo cáo Trạng thái Ngày** | Hàng ngày (17:00 ICT) | Tầng 1 (`reporter.py`) | `portfolio_daily_nav`, `portfolio_sleeve_daily_nav`, `agent_signals`, `v_holdings_by_sleeve`, `v_layer_attribution` | `reports/daily/YYYY-MM-DD.md` |
| **RPT-W01** | **Báo cáo Market Regime Tuần** | Hàng tuần (Cuối tuần) | Tầng 1 (`reporter.py`) | `market_regime_weekly`, `market_prices_daily` (`VNINDEX`, `VN30`), `stock_profiles_daily` (`v_stock_profiles_latest`) | `reports/weekly/YYYY-Www.md` |
| **RPT-W02** | **Báo cáo Tổng hợp Kết quả Đầu tư Tuần** | Hàng tuần (Cuối tuần) | **Agent 3** (Chế độ 1 — Portfolio Manager) | `v_nav_performance`, `v_sleeve_daily_performance`, `v_layer_attribution`, `v_holdings_by_sleeve`, `v_portfolio_compliance`, `trade_ledger` | `reports/weekly/` *(hoặc phụ lục tuần)* |
| **RPT-M01** | **Báo cáo Tái cân bằng Chu kỳ 4 Tuần** | Mỗi 4 tuần | Tầng 1 + **Agent 3** | `v_portfolio_compliance`, `v_current_holdings`, `market_regime_weekly` | `reports/rebalance/` *(quy hoạch)* |
| **RPT-Q01** | **Báo cáo Phân tích Chi tiết Doanh nghiệp** | Hàng quý (Sau BCTC) | Tầng 1 (số liệu) + **Agent 2** / Chủ đầu tư | `financial_fundamentals`, `financial_metrics`, `stock_volume_profile`, `v_stock_profiles_latest` | `reports/theses/<SYMBOL>.md` |
| **RPT-AD01** | **Bản Ghi nhớ Quyết định (Decision Memo)** | Khi có đề xuất giao dịch | **Agent 4** (Tổng hợp từ Agent 1, 2, 3) | Tổng hợp đầu ra Agent 1, 2 (`v_stock_profiles_latest`) và phản biện của Agent 3 (Chế độ 2) | Trình trực tiếp cho Chủ đầu tư |

---

## 2. Quy chuẩn Nội dung Bắt buộc của từng Báo cáo Trọng yếu

### 2.1. Báo cáo Market Regime Tuần (`RPT-W01`)
- Tổng kết biến động `VNINDEX`, `VN30` khung Tuần & Ngày.
- Số phiên phân phối (Distribution Days) trong 20–25 phiên gần nhất và các tín hiệu **VSA / Wyckoff** nổi bật.
- Độ rộng thị trường (`% mã > MA50`), dòng tiền ngành và khối ngoại.
- Kết luận trạng thái tuần mới (`RISK_ON` / `NEUTRAL` / `RISK_OFF`) và trần `Margin` cho phép.

### 2.2. Báo cáo Tổng hợp Kết quả Đầu tư Tuần (`RPT-W02`)
- Hiệu suất danh mục (**Phân lớp Hiệu quả / Multi-Layer Attribution**): `Total Fund TWR`, `Core TWR`, `Satellite TWR`, `VNINDEX`, `FUEVFVND` (shadow benchmark), `Core vs VNINDEX`, `Core vs FUEVFVND`, và `Satellite Value-Add` (`total_twr - core_twr`).
- Danh mục tách theo 3 bảng: **(a) CORE** (`CORE_DIAMOND10_HPG_EW`, kèm lệch vs mục tiêu 10%/mã), **(b) SATELLITE** (đánh dấu mã trùng `CORE`), và **(c) Tổng hợp phơi nhiễm gộp theo mã**.
- Đóng góp lợi nhuận theo từng hợp phần: **Core (`CORE_DIAMOND10_HPG_EW`: 10 mã đều 10%)**, **Nhóm Ngân hàng Satellite**, **Satellite khác**, và **chi phí/hiệu quả sử dụng Margin**.
- Trạng thái tuân thủ tỷ lệ **40:60** Core-Satellite (trần `10%`/mã và `RISK_OFF` bank=`0%` chỉ áp dụng cho `SATELLITE`, không áp dụng cho `CORE`) và nhắc lịch tái cân bằng nếu lệch ngưỡng hoặc đến chu kỳ 4 tuần.
- **Lưu trữ dữ liệu:** Không xuất/commit file CSV giao dịch hay hiệu suất lên GitHub — toàn bộ dữ liệu gốc được lưu trên Supabase.

### 2.3. Báo cáo Phân tích Chi tiết Doanh nghiệp (`RPT-Q01`)
- **Điều kiện tiên quyết:** Cổ phiếu phải có báo cáo này mới được đưa vào `Watchlist`; mọi giao dịch đều phải tham chiếu bản cập nhật quý mới nhất.
- **Cấu trúc bắt buộc:**
  1. *Phân tích Cơ bản:* Tăng trưởng, hiệu quả sinh lời (`ROE`/`ROA`/`ROIC`), sức khỏe tài chính (`D/E`, `CFO`), định giá, Moat/Catalyst và rủi ro.
     - **Quy chuẩn tính `P/E` và `P/B` (bắt buộc loại trừ lợi ích cổ đông thiểu số — `ex-MI`):**
       - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / Số CP lưu hành` (`isa22`: LNST cổ đông công ty mẹ, đã loại trừ `isa21`) → `P/E = Thị giá / EPS_TTM (ex-MI)`.
       - `BVPS (ex-MI) = (bsa78 - bsa210) / Số CP lưu hành` (`bsa78`: Tổng VCSH; `bsa210`: Lợi ích cổ đông không kiểm soát) → `P/B = Thị giá / BVPS (ex-MI)`.
     - **Quy chuẩn tính Chu kỳ tiền mặt (`CCC`, doanh nghiệp phi tài chính):**
       - `CCC = DSO + DIO - DPO` (tính trực tiếp từ `daySaleOutstanding`, `daysInventoryOutstanding`, `daysPayableOutstanding`; **không** dùng trực tiếp `statistics.cashCycle` của Vietcap do sai lệch công thức nguồn).
  2. *Phân tích Kỹ thuật (Tập trung Volume Profile):* Bản đồ cung–cầu theo giá (`POC`, `VAH/VAL`, `HVN`, `LVN`) và các vùng giá chiến lược (vùng gom, vùng breakout, vùng chốt lời).
     - **Quy chuẩn dữ liệu giá (bắt buộc sử dụng giá sau điều chỉnh — `adj_close`):** Mọi tính toán về giá đóng cửa lịch sử, hiệu suất (`6M`/`YTD`/`1Y`/`3Y`), đường trung bình động (`MA20`/`MA50`/`MA100`/`MA200`), đỉnh/đáy 52 tuần (`Drawdown`) và `Volume Profile` (`60D`/`120D`/`250D`) phải sử dụng `adj_close` (và `open`, `high`, `low` nhân cùng tỷ lệ điều chỉnh `adj_close / close` khi có dữ liệu hợp lệ; chỉ fallback về `close` nếu `adj_close` bị thiếu). Không trộn giá trước và sau ngày GDKHQ trong cùng một cửa sổ tính toán.

### 2.4. Bản Ghi nhớ Quyết định Giao dịch (`RPT-AD01`)
- Tóm tắt bối cảnh thị trường (Agent 1), luận điểm & điểm mua/bán cổ phiếu (Agent 2).
- Danh sách điểm phản biện & kết quả kiểm tra Pre-Trade Gate (Agent 3 — Chế độ 2).
- Các phương án hành động (Mua / Bán / Giữ / Không hành động) kèm khối lượng cổ phiếu tính sẵn (`3%–5%` NAV), Stop-loss và Target để **Chủ đầu tư phê duyệt cuối cùng**.
