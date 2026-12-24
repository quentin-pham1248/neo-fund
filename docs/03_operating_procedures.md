# DOC-03: Quy trình Vận hành Chuẩn (SOP) — neo-fund

Quy trình vận hành của **neo-fund** được chuẩn hóa theo 5 chu kỳ hoạt động, đảm bảo tính kỷ luật xuyên suốt từ khâu thu thập dữ liệu đến thực thi giao dịch.

---

## 1. SOP-01: Vận hành Hàng ngày (09:00 ICT, Thứ 3 – Thứ 7)
- **Đơn vị thực hiện:** Tầng 1 Tự động (GitHub Actions `daily_pipeline.yml` chạy `fund run-daily --no-fundamentals`, bắt đầu từ `2026-12-21`).
- **Các bước thực hiện:**
  1. Đồng bộ giá đóng cửa OHLCV mới nhất và sự kiện doanh nghiệp vào Supabase *(dữ liệu BCTC/fundamentals được tách sang workflow `fundamentals_sync.yml` chạy mỗi 12 tuần, bắt đầu Chủ Nhật `2027-02-07`)*.
  2. Chạy `MarketAnalyzer` cập nhật chỉ báo kỹ thuật (`MA`, `RSI(14)`) và tín hiệu VSA ngày.
  3. Chạy `NavCalculator` hạch toán sự kiện quyền đến hạn theo từng sleeve (`CORE` / `SATELLITE`), tính NAV toàn quỹ và NAV hai sleeve (đã khấu trừ **lãi vay Margin tích lũy qua các ngày**), TWR lũy kế, kiểm tra tuân thủ danh mục (`check_allocation_compliance`) và kiểm tra ngưỡng cắt lỗ cứng (`-7%` đến `-8%`) ở `SATELLITE`.
  4. Xuất báo cáo trạng thái ngày vào `reports/daily/YYYY-MM-DD.md` (không commit file CSV giao dịch/hiệu suất lên GitHub — toàn bộ dữ liệu nằm trên Supabase).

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
       - `Risk-Off`: Cấm mở vị thế mới ở Satellite; **Margin `0%`**; cho phép hạ toàn bộ Satellite (kể cả **Ngân hàng Satellite về `0%`** — **không áp dụng cho các mã ngân hàng trong `CORE`**). Trường hợp rủi ro nhất giữ **`40%` NAV tại rổ Core `CORE_DIAMOND10_HPG_EW`** và **`60%` tiền mặt** ở Satellite.
  2. **Đánh giá Danh mục & Soạn Báo cáo Tuần:** Chạy `fund attribution` để đối chiếu phân lớp hiệu quả (Total TWR, Core TWR, Satellite TWR, `VNINDEX`, shadow benchmark `FUEVFVND`, Satellite Value-Add = `total_twr - core_twr`); Agent 3 (Chế độ 1) soạn Báo cáo Tổng hợp Kết quả Đầu tư Tuần trình Chủ đầu tư.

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
   - [ ] Giao dịch được gắn đúng `--sleeve` (`core` cho rổ `CORE_DIAMOND10_HPG_EW`, `satellite` cho giao dịch chủ động) và không xâm phạm **`40%` Core**?
   - [ ] Đảm bảo tỷ trọng nhóm **Ngân hàng `SATELLITE`** (`20%–30%` khi Risk-On/Neutral; `0%` khi Risk-Off — **không áp dụng cho `CORE`**)?
   - [ ] Quy mô lệnh ứng với **`3% – 5%` Vốn tự có** và tổng vị thế mã `SATELLITE` sau khớp lệnh **`<= 10%` Vốn tự có** (**chỉ áp dụng cho `SATELLITE`**)?
   - [ ] Trạng thái `Market Regime` cho phép mua mới và tỷ lệ `Margin` trong giới hạn (`0%` nếu không phải Risk-On; tối đa `20%–40%` nếu Risk-On)?
   - [ ] Đã tham chiếu **Báo cáo Doanh nghiệp cập nhật mới nhất** (`reports/theses/<SYMBOL>.md`), phù hợp bản đồ `Volume Profile` (không mua đuổi `> 5%`), có Stop-loss, Target và `Reward / Risk >= 2:1`?
3. **Trình & Phê duyệt:** Agent 4 xuất **Decision Memo** → Chủ đầu tư ra quyết định cuối cùng và ghi nhận giao dịch qua `fund trade --sleeve core|satellite` (nạp tiền tự động chia 40/60 bằng `fund cash-in`, điều chuyển nội bộ giữa 2 sleeve bằng `fund transfer-cash`).

---

## 5. SOP-05: Tái cân bằng Danh mục (Định kỳ mỗi 4 tuần — Toàn bộ danh mục gồm cả Core)
- **Thực hiện vào cuối tuần thứ 4 của mỗi chu kỳ (áp dụng đồng nhất cho cả `CORE` và `SATELLITE`):**
  1. Tầng 1 đo tỷ trọng thực tế so với cấu trúc chuẩn (`40% Core CORE_DIAMOND10_HPG_EW` gồm 10 mã đều 10%/mã: `MWG, GMD, FPT, TCB, MBB, VPB, HDB, REE, ACB, HPG` với biên độ lệch nội bộ `±2.5%`; `60% Satellite` gồm `20%–30% Ngân hàng` hoặc `0%` nếu Risk-Off, trần `10%`/mã chỉ áp dụng cho `SATELLITE`, tỷ lệ Margin).
  2. Nếu tỷ lệ `40:60` lệch ngưỡng `±5%` hoặc bất kỳ mã nào trong `CORE` lệch biên `±2.5%` so với mục tiêu `10%` hoặc mã `SATELLITE` tăng vượt trần `10%` vốn tự có: dùng `fund transfer-cash --from ... --to ... --amount ...` để điều chuyển vốn nội bộ (trung lập với TWR) và tái cân bằng rổ Core qua `fund sync-core-basket`.
  3. Rà soát và loại bỏ các mã Satellite yếu hơn `VNINDEX` (laggard pruning).
  4. Tự động chạy `funds_sync.yml` (`fund sync-funds`) theo chu kỳ mỗi 4 tuần để cập nhật lịch sử top 10 cổ phiếu nắm giữ lớn nhất theo từng tháng của các quỹ cổ phiếu làm cơ sở tham khảo (yêu cầu `VIETCAP_ACCESS_TOKEN` còn hạn).
