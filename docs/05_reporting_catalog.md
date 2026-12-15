# DOC-05: Danh mục & Quy chuẩn Hệ thống Báo cáo — neo-fund

Tài liệu này quy định danh sách chính thức các báo cáo phục vụ vận hành và ra quyết định của **neo-fund**. *(Lưu ý: Các mẫu biểu/file báo cáo mẫu sẽ được triển khai ở giai đoạn tiếp theo sau khi hoàn thiện hệ thống).*

---

## 1. Danh mục Báo cáo Chính thức

| Mã báo cáo | Tên báo cáo | Tần suất | Đơn vị soạn thảo | Nguồn dữ liệu chính | Nơi lưu trữ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-D01** | **Báo cáo Trạng thái Ngày** | Hàng ngày (15:30 ICT) | Tầng 1 (`reporter.py`) | `portfolio_daily_nav`, `agent_signals`, `v_current_holdings` | `reports/daily/YYYY-MM-DD.md` |
| **RPT-W01** | **Báo cáo Market Regime Tuần** | Hàng tuần (Cuối tuần) | Tầng 1 (`reporter.py`) | `market_regime_weekly`, `market_prices_daily` (`VNINDEX`, `VN30`) | `reports/weekly/YYYY-Www.md` |
| **RPT-W02** | **Báo cáo Tổng hợp Kết quả Đầu tư Tuần** | Hàng tuần (Cuối tuần) | **Agent 3** (Chế độ 1 — Portfolio Manager) | `v_nav_performance`, `v_current_holdings`, `v_portfolio_compliance`, `trade_ledger` | `reports/weekly/` *(hoặc phụ lục tuần)* |
| **RPT-M01** | **Báo cáo Tái cân bằng Chu kỳ 4 Tuần** | Mỗi 4 tuần | Tầng 1 + **Agent 3** | `v_portfolio_compliance`, `v_current_holdings`, `market_regime_weekly` | `reports/rebalance/` *(quy hoạch)* |
| **RPT-Q01** | **Báo cáo Phân tích Chi tiết Doanh nghiệp** | Hàng quý (Sau BCTC) | Tầng 1 (số liệu) + **Agent 2** / Chủ đầu tư | `financial_fundamentals`, `financial_metrics`, `stock_volume_profile` | `reports/theses/<SYMBOL>.md` |
| **RPT-AD01** | **Bản Ghi nhớ Quyết định (Decision Memo)** | Khi có đề xuất giao dịch | **Agent 4** (Tổng hợp từ Agent 1, 2, 3) | Tổng hợp đầu ra Agent 1, 2 và phản biện của Agent 3 (Chế độ 2) | Trình trực tiếp cho Chủ đầu tư |

---

## 2. Quy chuẩn Nội dung Bắt buộc của từng Báo cáo Trọng yếu

### 2.1. Báo cáo Market Regime Tuần (`RPT-W01`)
- Tổng kết biến động `VNINDEX`, `VN30` khung Tuần & Ngày.
- Số phiên phân phối (Distribution Days) trong 20–25 phiên gần nhất và các tín hiệu **VSA / Wyckoff** nổi bật.
- Độ rộng thị trường (`% mã > MA50`), dòng tiền ngành và khối ngoại.
- Kết luận trạng thái tuần mới (`RISK_ON` / `NEUTRAL` / `RISK_OFF`) và trần `Margin` cho phép.

### 2.2. Báo cáo Tổng hợp Kết quả Đầu tư Tuần (`RPT-W02`)
- Hiệu suất danh mục (TWR tuần, TWR lũy kế từ đầu năm/từ khi lập quỹ) so sánh trực tiếp với benchmark **`VNINDEX`** (Alpha/Beta, Max Drawdown).
- Đóng góp lợi nhuận theo từng hợp phần: **Core (`FUEVFVND`)**, **Nhóm Ngân hàng**, **Satellite khác**, và **chi phí/hiệu quả sử dụng Margin**.
- Trạng thái tuân thủ tỷ trọng và nhắc lịch tái cân bằng nếu đến chu kỳ 4 tuần.

### 2.3. Báo cáo Phân tích Chi tiết Doanh nghiệp (`RPT-Q01`)
- **Điều kiện tiên quyết:** Cổ phiếu phải có báo cáo này mới được đưa vào `Watchlist`; mọi giao dịch đều phải tham chiếu bản cập nhật quý mới nhất.
- **Cấu trúc bắt buộc:**
  1. *Phân tích Cơ bản:* Tăng trưởng, hiệu quả sinh lời (`ROE`/`ROA`/`ROIC`), sức khỏe tài chính (`D/E`, `CFO`), định giá, Moat/Catalyst và rủi ro.
  2. *Phân tích Kỹ thuật (Tập trung Volume Profile):* Bản đồ cung–cầu theo giá (`POC`, `VAH/VAL`, `HVN`, `LVN`) và các vùng giá chiến lược (vùng gom, vùng breakout, vùng chốt lời).

### 2.4. Bản Ghi nhớ Quyết định Giao dịch (`RPT-AD01`)
- Tóm tắt bối cảnh thị trường (Agent 1), luận điểm & điểm mua/bán cổ phiếu (Agent 2).
- Danh sách điểm phản biện & kết quả kiểm tra Pre-Trade Gate (Agent 3 — Chế độ 2).
- Các phương án hành động (Mua / Bán / Giữ / Không hành động) kèm khối lượng cổ phiếu tính sẵn (`3%–5%` NAV), Stop-loss và Target để **Chủ đầu tư phê duyệt cuối cùng**.
