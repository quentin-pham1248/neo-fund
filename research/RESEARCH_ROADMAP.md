# Lộ trình Nghiên cứu Định lượng & Kiểm định Thực tế — `neo-fund` (2027)

Tài liệu này hoạch định danh mục các đề tài nghiên cứu dự kiến của phân hệ `neo-fund-research`, bám sát triết lý đầu tư **Core–Satellite (40:60)**, **Market Regime**, **VSA/Wyckoff**, **Volume Profile** và **phân tích cơ bản doanh nghiệp** của quỹ `neo-fund`.

---

## 1. Nguyên tắc & Nhịp độ Thực hiện
- **Tần suất tối thiểu:** **1 nghiên cứu / 3 tuần** (18 đề tài trong năm 2027, bắt đầu từ **04/01/2027**).
- **Dữ liệu nguồn:** Truy vấn *read-only* từ Supabase (`market_prices_daily`, `financial_fundamentals`, `financial_metrics`, `market_regime_weekly`, `stock_volume_profile`, `institutional_funds`, `fund_holdings`, `corporate_events`, `analytics.*`).
- **Chuẩn đầu ra:** Mỗi đề tài khởi tạo bằng `neo-research-new <id>_<ten_de_tai>` theo quy trình 4 bước tại [README.md](README.md):
  1. Câu hỏi nghiên cứu ($RQ$) & Giả thuyết ($H_0 / H_1$).
  2. Code định lượng tái lập (`run_study.py`) — lưu ý tránh *look-ahead bias* & *survivorship bias*, có tính phí/thuế.
  3. Kết quả kiểm định ($t$-stat, $p$-value, Sharpe, Max Drawdown, Win-rate, sensitivity).
  4. Kết luận & **đề xuất điều chỉnh cụ thể** cho quy chế/tham số quỹ `neo-fund` (nếu có).

---

## 2. Danh sách Đề tài Nghiên cứu Dự kiến (2027)

*(Các đề tài có dấu ⭐ là ý tưởng ưu tiên do Chủ đầu tư đề xuất.)*

| ID | Khung thời gian | Đề tài nghiên cứu | Nhóm trụ cột | Liên hệ với `neo-fund` |
| :---: | :---: | :--- | :--- | :--- |
| **001** | `04/01 – 24/01` | ⭐ **So sánh hiệu quả đầu tư rổ Core 10 cổ phiếu (`CORE_DIAMOND10_HPG_EW`) với `FUEVFVND` và một số biến thể khác** *(VD: Equal-Weight vs Cap-Weight, có/không có HPG, ngưỡng tái cân bằng 4 tuần ±2.5%)* | Core–Satellite | Xác thực cấu trúc **40% Core** hiện tại và kiểm định lợi thế ròng sau phí/thuế so với shadow benchmark `FUEVFVND`. |
| **002** | `25/01 – 14/02` | ⭐ **Kiểm định mô hình Fama–French 3 nhân tố tại Việt Nam** *(loại trừ cổ phiếu ngân hàng, tài chính, bảo hiểm)* | Asset Pricing | Xây dựng bộ nhân tố `MKT`, `SMB`, `HML` chuẩn tại VN để làm thước đo đánh giá Alpha thực sự của danh mục Satellite. |
| **003** | `15/02 – 07/03` | ⭐ **Kiểm định độ tương quan của các cổ phiếu trong cùng ngành** *(so sánh chế độ thị trường bình thường vs sụt giảm mạnh — tail correlation)* | Portfolio Risk | Kiểm soát rủi ro tập trung ẩn khi trần `10%/mã` ở Satellite có thể dồn vào cùng một ngành có tương quan cao. |
| **004** | `08/03 – 28/03` | ⭐ **Phân tích chi tiết báo cáo tài chính doanh nghiệp hệ sinh thái Vingroup** *(VIC, VHM, VRE, các công ty liên kết — cấu trúc nợ, dòng tiền, giao dịch liên quan)* | Fundamental / Thesis | Chuẩn hóa phương pháp phân tích BCTC tập đoàn đa ngành & đánh giá mức độ phù hợp đưa vào `Watchlist`. |
| **005** | `29/03 – 18/04` | **Kiểm định tần suất tái cân bằng 4 tuần vs Hàng quý & biên độ lệch (±2.5% / ±5%)** *(tính đầy đủ phí giao dịch & thuế bán 0.1%)* | Core–Satellite | Đánh giá trực tiếp tác động của SOP-05 mới (tái cân bằng toàn danh mục mỗi 4 tuần) lên TWR và chi phí giao dịch. |
| **006** | `19/04 – 09/05` | **Hiệu quả bộ lọc `Market Regime` (Risk-On / Neutral / Risk-Off) lên lợi nhuận và Max Drawdown** | Market Regime | Kiểm định xem quy tắc dừng mua mới và hạ Margin về 0% ở `Neutral/Risk-Off` có thực sự cải thiện Sharpe hay gây trễ nhịp sóng. |
| **007** | `10/05 – 30/05` | **Quy tắc Ngân hàng Satellite (`20%–30%`, về `0%` khi Risk-Off) trong chu kỳ lãi suất** | Sector Allocation | Đo lường lợi thế/chi phí cơ hội của việc tách riêng tỷ trọng nhóm Ngân hàng ở cấu phần Satellite. |
| **008** | `31/05 – 20/06` | **Kiểm định các mẫu hình VSA/Wyckoff (`Stopping Volume`, `No Supply`, `SOS`, `Upthrust`)** | Technical / Timing | Đo lường Win-rate, Profit Factor và lợi nhuận kỳ vọng `T+5 / T+20 / T+60` của từng tín hiệu VSA trên rổ `VN100`. |
| **009** | `21/06 – 11/07` | **Kiểm định sức mạnh dự báo của `Volume Profile` (`POC`, `VAH/VAL`, `HVN`, `LVN`)** | Technical / Timing | Đánh giá xác suất đảo chiều/bứt phá tại các vùng giá trọng yếu để tối ưu điểm mua và mục tiêu chốt lời. |
| **010** | `12/07 – 01/08` | **Kiểm định ngưỡng cắt lỗ cứng (`-7%` đến `-8%`) so với cắt lỗ theo biến động (`ATR`) & VSA** | Risk Management | So sánh hiệu quả bảo vệ vốn và hiện tượng bị *stop-hunt* trên các cổ phiếu thanh khoản cao của `VN30/VN100`. |
| **011** | `02/08 – 22/08` | **Mô phỏng chiến lược dùng đòn bẩy Margin (`0%` vs `20%` vs `40%`) theo điều kiện lãi đệm** | Leverage / Sizing | Kiểm tra rủi ro drawdown và chi phí lãi vay Margin thực tế trong các giai đoạn `Risk-On` ngắn và giả (false breakout). |
| **012** | `23/08 – 12/09` | **Độ tin cậy của tín hiệu đồng thuận quỹ cổ phiếu (`fund_holdings` consensus)** | Smart Money | Kiểm định xem các mã được nhiều quỹ cổ phiếu/ETF tăng tỷ trọng theo tháng có tạo excess return sau đó hay không. |
| **013** | `13/09 – 03/10` | **Kiểm định hiệu ứng Earnings Drift (PEAD) sau mùa BCTC quý tại Việt Nam** | Fundamental / Event | Hỗ trợ tối ưu thời điểm cập nhật `Watchlist` và giải ngân sau ngày công bố BCTC (SOP-03). |
| **014** | `04/10 – 24/10` | **Mở rộng Fama–French 5 nhân tố (thêm `RMW` – Profitability & `CMA` – Investment) tại Việt Nam** | Asset Pricing | Tiếp nối nghiên cứu `002`, kiểm tra vai trò của chất lượng lợi nhuận (`ROE/ROIC`) trong việc giải thích tỷ suất sinh lời. |
| **015** | `25/10 – 14/11` | **Phân tích định giá & chất lượng tài sản nhóm Ngân hàng trong `Watchlist`** *(TCB, MBB, VPB, HDB, ACB — NIM, NPL, LLR, CASA)* | Fundamental / Thesis | Chuẩn hóa khung chấm điểm cơ bản riêng cho cổ phiếu ngân hàng (do không áp dụng được Fama–French phi tài chính). |
| **016** | `15/11 – 05/12` | **So sánh phương pháp phân bổ tỷ trọng Satellite (`Equal-Weight`, `Risk Parity`, `Conviction-Weighted`)** | Portfolio Construction | Kiểm tra xem có nên điều chỉnh quy mô lệnh chuẩn `3%–5%` theo độ biến động của từng mã hay không. |
| **017** | `06/12 – 26/12` | **Đánh giá hiệu ứng sự kiện doanh nghiệp (cổ tức tiền mặt, cổ phiếu thưởng, chia tách) lên giá** | Event Study | Tối ưu cách xử lý vị thế trước/sau ngày GDKHQ dựa trên dữ liệu `corporate_events`. |
| **018** | `27/12 – 16/01/2028` | **Tổng kết thực nghiệm năm 2027 & Attribution toàn diện danh mục `neo-fund`** | Annual Review | Đối chiếu toàn bộ giả định của Hiến chương với dữ liệu giao dịch thực tế năm 2027 để lập kế hoạch 2028. |

---

## 3. Ý tưởng Mở rộng (Backlog)
Các chủ đề dự phòng để thay thế hoặc bổ sung khi hoàn thành sớm:
- Phân tích chuyên sâu chuỗi giá trị ngành Thép (`HPG`), Bán lẻ (`MWG`), Công nghệ (`FPT`), Cảng biển & Logistics (`GMD`).
- Kiểm định hiện tượng thanh khoản & *slippage* khi quy mô vốn NAV tăng lên các mốc cao hơn.
- Xây dựng chỉ báo độ rộng thị trường tổng hợp (`% mã trên MA20/MA50`, `Advance/Decline`) dự báo sớm chuyển pha `Risk-Off`.
