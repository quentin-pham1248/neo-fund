# DOC-03: Quy trình Vận hành Chuẩn (SOP) — neo-fund

Quy trình vận hành của **neo-fund** được chuẩn hóa theo 5 chu kỳ hoạt động, đảm bảo tính kỷ luật xuyên suốt từ khâu thu thập dữ liệu đến thực thi giao dịch.

---

## 1. SOP-01: Vận hành Hàng ngày (17:00 ICT, Thứ 2 – Thứ 6)
- **Đơn vị thực hiện:** Tầng 1 Tự động (GitHub Actions `daily_pipeline.yml` chạy `fund sync-daily` và `fund run-daily`, bắt đầu từ `2026-12-21`).
- **Các bước thực hiện:**
  1. Đồng bộ giá đóng cửa OHLCV mới nhất, BCTC cập nhật và sự kiện doanh nghiệp vào Supabase.
  2. Chạy `MarketAnalyzer` cập nhật chỉ báo kỹ thuật (`MA`, `RSI(14)`) và tín hiệu VSA ngày.
  3. Chạy `NavCalculator` hạch toán sự kiện quyền đến hạn, tính NAV cuối ngày (đã khấu trừ **lãi vay Margin tích lũy qua các ngày**), TWR lũy kế, kiểm tra tuân thủ danh mục (`check_allocation_compliance`) và kiểm tra ngưỡng cắt lỗ cứng (`-7%` đến `-8%`).
  4. Xuất báo cáo trạng thái ngày vào `reports/daily/YYYY-MM-DD.md`.

---

## 2. SOP-02: Đánh giá Thị trường & Kết quả Đầu tư Hàng tuần (09:00 ICT, Chủ nhật)
- **Đơn vị thực hiện:** Tầng 1 Tự động (GitHub Actions `weekly_report.yml` chạy `fund run-weekly`, bắt đầu từ `2026-12-27`, đồng thời đẩy báo cáo `reports/weekly/*.md` lên repo) + Agent 1 + Agent 3 (Chế độ 1).
- **Các bước thực hiện:**
  1. **Phân tích Điều kiện Thị trường (`VNINDEX`, `VN30`):**
     - Đánh giá xu hướng khung Tuần (`MA10W`, `MA20W`, `MA50W`) và Ngày (`MA20`, `MA50`, `MA200`), thanh khoản tuần và số phiên phân phối trong 20–25 phiên gần nhất.
     - Phân tích **VSA / Wyckoff** (3 quy luật Wyckoff; pha Tích lũy/Phân phối; các mẫu hình `Stopping Volume`, `No Supply`, `SOS` vs `Upthrust`, `Effort without Result`, `No Demand`) và cấu trúc độ rộng thị trường.
     - Chốt trạng thái **Market Regime** cho tuần giao dịch tiếp theo:
       - `Risk-On`: Giải ngân Satellite (tối đa `60%` vốn tự có); cho phép Margin `20%–40%` nếu có lãi đệm; Ngân hàng `25%–30%`.
       - `Neutral`: Thăm dò Satellite (`20%–40%` vốn tự có); **Margin `0%`**; Ngân hàng `20%`.
       - `Risk-Off`: Cấm mở vị thế mới; **Margin `0%`**; cho phép hạ toàn bộ Satellite (kể cả **Ngân hàng về `0%`**). Trường hợp rủi ro nhất chỉ giữ duy nhất **`40%` NAV tại Core `FUEVFVND`** và **`60%` tiền mặt**.
  2. **Đánh giá Danh mục & Soạn Báo cáo Tuần:** Agent 3 (Chế độ 1) phân tích hiệu suất TWR ròng so với `VNINDEX`, đóng góp từng hợp phần và soạn Báo cáo Tổng hợp Kết quả Đầu tư Tuần trình Chủ đầu tư.

---

## 3. SOP-03: Cập nhật `Watchlist` & Báo cáo Doanh nghiệp Hàng quý
- **Thời điểm:** Ngay sau mỗi kỳ công bố Báo cáo Tài chính (BCTC) quý.
- **Quy tắc tiên quyết:** Cổ phiếu **bắt buộc phải có Báo cáo Phân tích Chi tiết Doanh nghiệp** (`reports/theses/<SYMBOL>.md`) trước khi được đưa vào `Watchlist`.
- **Nội dung bắt buộc của Báo cáo Doanh nghiệp:**
  1. **Phân tích Cơ bản:** Tăng trưởng Doanh thu/LNST (YoY, QoQ), biên lợi nhuận, `ROE`/`ROA`/`ROIC`, sức khỏe tài chính (`D/E`, `CFO` vs LNST), định giá (`P/E`, `P/B`, `EV/EBITDA`, `PEG`), Moat/Catalyst và thanh khoản tối thiểu (`>= 10–20 tỷ VND/phiên`).
  2. **Phân tích Kỹ thuật (Tập trung Volume Profile):** Xây dựng bản đồ cung–cầu theo giá trung/dài hạn (`POC`, `VAH/VAL`, `HVN`, `LVN`) để định vị sẵn vùng tích lũy, vùng breakout và vùng chốt lời.
  3. **Tham khảo Dữ liệu Đồng thuận Quỹ Cổ phiếu:** Đối chiếu `analytics.v_fund_consensus_holdings` (từ `fund sync-funds`) để phát hiện các cổ phiếu đang được nhiều quỹ cổ phiếu/ETF nắm giữ với tỷ trọng cao nhưng chưa có trong `Watchlist`.
- **Đầu ra:** Chủ đầu tư phê duyệt danh sách `Watchlist` chính thức cho quý mới (loại mã suy yếu, bổ sung mã đạt chuẩn).

---

## 4. SOP-04: Quy trình Đặt lệnh & Thực thi Giao dịch (On-Demand)
1. **Sàng lọc Setup (Agent 2):** Chỉ xét các mã trong `Watchlist` có báo cáo quý mới nhất; tìm điểm mua theo nền giá, `Volume Profile` và tín hiệu `VSA/Wyckoff` (`Spring`, `No Supply`, `SOS`, `LPS`).
2. **Phản biện & Kiểm tra Pre-Trade Gate (Agent 3 — Chế độ 2):**
   - [ ] Giao dịch chỉ dùng vốn **Satellite** hoặc **Margin** hợp lệ (không xâm phạm **`40%` Core `FUEVFVND`**)?
   - [ ] Đảm bảo tỷ trọng nhóm **Ngân hàng** (`20%–30%` khi Risk-On/Neutral; `0%` khi Risk-Off)?
   - [ ] Quy mô lệnh ứng với **`3% – 5%` Vốn tự có** và tổng vị thế mã sau khớp lệnh **`<= 10%` Vốn tự có**?
   - [ ] Trạng thái `Market Regime` cho phép mua mới và tỷ lệ `Margin` trong giới hạn (`0%` nếu không phải Risk-On; tối đa `20%–40%` nếu Risk-On)?
   - [ ] Đã tham chiếu **Báo cáo Doanh nghiệp cập nhật mới nhất** (`reports/theses/<SYMBOL>.md`), phù hợp bản đồ `Volume Profile` (không mua đuổi `> 5%`), có Stop-loss, Target và `Reward / Risk >= 2:1`?
3. **Trình & Phê duyệt:** Agent 4 xuất **Decision Memo** → Chủ đầu tư ra quyết định cuối cùng và ghi nhận giao dịch qua `fund trade`.

---

## 5. SOP-05: Tái cân bằng Danh mục (Định kỳ mỗi 4 tuần)
- **Thực hiện vào cuối tuần thứ 4 của mỗi chu kỳ:**
  1. Tầng 1 đo tỷ trọng thực tế so với cấu trúc chuẩn (`40% Core FUEVFVND`, `20%–30% Ngân hàng` theo mức Margin hoặc `0%` nếu Risk-Off, trần `10%`/mã Satellite, tỷ lệ Margin).
  2. Nếu hợp phần lệch ngưỡng (ví dụ `±5%`) hoặc mã Satellite tăng vượt trần `10%` vốn tự có: chốt bớt phần vượt trần hoặc điều chuyển vốn về tỷ trọng mục tiêu.
  3. Rà soát và loại bỏ các mã Satellite yếu hơn `VNINDEX` (laggard pruning).
  4. Tự động chạy `funds_sync.yml` (`fund sync-funds`) theo chu kỳ mỗi 4 tuần để cập nhật lịch sử top 10 cổ phiếu nắm giữ lớn nhất theo từng tháng của các quỹ cổ phiếu làm cơ sở tham khảo (yêu cầu `VIETCAP_ACCESS_TOKEN` còn hạn).
