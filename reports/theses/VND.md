# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — VND

> **Mã cổ phiếu:** `VND` — Công ty Cổ phần Chứng khoán VNDIRECT (VNDIRECT Securities Corp)
> **Phân loại doanh nghiệp:** `FINANCIAL — SECURITIES` (Doanh nghiệp Tài chính / Công ty Chứng khoán)
> **Nhóm danh mục neo-fund:** `SATELLITE` (Watchlist — `public.watchlist.group_type = 'SATELLITE'`, `is_active = true`, `market_tickers.is_watchlist = true`)
> **Lưu ý quy chế:** Thuộc sleeve `SATELLITE` / `WATCHLIST`, **chịu** quy tắc quản trị rủi ro và giới hạn tỷ trọng theo chế độ thị trường (`market_regime_weekly`) của `neo-fund`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q4/2025–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-28` (`market_prices_daily`)
> **Ngày lập / nâng cấp báo cáo:** `2026-12-29`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **11,250 VND** | `market_prices_daily` (**sát đáy 52W `11,200`**) |
| Số CP lưu hành (Q3/2026) | **1,522.30 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-28` | **17,125.9 tỷ VND** | `11,250 × 1,522.30M` |
| Doanh thu TTM / LNST CĐ mẹ TTM | **6,818.5 / 2,099.4 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isa3`, `isa22`) |
| `P/E` (**ex-MI**) / `P/B` (**ex-MI**) | **8.16x / 0.79x** | EPS TTM **1,379 VND**; BVPS **14,295 VND** (`bsa210 = 0`, `isa21 = 0`) |
| `ROE` / `ROA` / `ROIC` (Q3/2026 TTM) | **9.82% / 4.30% / 9.49%** | `statistics.roe`, `roa`, `roic` |
| Dư nợ Margin / VCSH (`bss215 / bsa78`) | **12,231.9 tỷ (56.2%)** | Trần pháp lý 200% — dư địa mở rộng lớn nhất (**~31.3 nghìn tỷ**) |
| Tài sản `FVTPL` / Tổng tài sản (`bsa6 / bsa53`) | **22,612.1 tỷ (49.5%)** | Tương đương **103.9% VCSH** *(watch-item trọng yếu)* |
| Tỷ suất cổ tức tiền mặt FY2025 (tại `11,250`) | **4.44%/năm** (`500 VND/CP`) | `corporate_events` (duy trì đều `500 VND` 4 năm liền) |
| Thanh khoản TB 20 phiên | **120.01 tỷ VND/phiên** | `market_prices_daily` (thanh khoản cao) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **1 quỹ** nắm giữ | `PBIF` (**5,000 CP**, ~68 triệu, tỷ trọng `0.24%`) |

**Luận điểm cốt lõi:**
VND đang giao dịch ở **mức định giá rẻ nhất nhóm công ty chứng khoán lớn**: **`P/B ex-MI = 0.79x`** (chiết khấu **`-21%`** dưới giá trị sổ sách `14,295 VND/CP`), **`P/E ex-MI = 8.16x`** (thấp hơn `SSI` `10.89x` và `VCI` `12.21x`), trong khi **`ROE = 9.82%`** và **`ROIC = 9.49%`** cao hơn cả `VCI` (`ROE 8.08%`). Điểm cộng cấu trúc là **đòn bẩy tài chính đã hạ về mức rất an toàn (`Vay có lãi / VCSH = 0.92x`, giảm mạnh từ `2.08x` FY2021)**, **`Margin / VCSH` chỉ `56.2%`**, và **không phát hành pha loãng thêm trong năm 2025–2026**. Tuy nhiên, mức chiết khấu sâu dưới sổ sách phản ánh **3 rủi ro lớn**: (i) **`FVTPL` chiếm tới `49.5%` tổng tài sản (`22,612.1 tỷ`)**, (ii) **mảng môi giới suy giảm mạnh** (`114.6 tỷ` Q3/2026, chỉ còn `6.7%` doanh thu), và (iii) **gần như không có sự đồng thuận từ quỹ tổ chức (chỉ 1 quỹ)**.

---

## 2. Phân tích Cơ bản (Đặc thù Công ty Chứng khoán)

### 2.1. Quy mô Thu nhập, Cơ cấu Doanh thu & Tăng trưởng (FY2021 – FY2025 & Q4/2025–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Tổng doanh thu HĐ (`isa3`)** | 6,039.2 | 6,829.2 | 6,561.4 | 5,324.9 | 6,640.2 | 1,427.5 | 1,807.0 | 1,869.2 | 1,714.8 | **6,818.5** |
| Lãi từ tài sản `FVTPL` (`iss115`) | 2,477.5 | 3,293.8 | 3,803.2 | 2,758.1 | 3,453.3 | 588.9 | 1,000.3 | 1,099.8 | 1,137.1 | **3,826.1** |
| Lỗ từ tài sản `FVTPL` (`iss124`) | -1,092.3 | -2,640.5 | -1,495.9 | -1,261.3 | -1,567.0 | -440.3 | -487.8 | -483.1 | -702.4 | **-2,113.6** |
| *Lãi ròng `FVTPL` (gộp)* | *1,385.2* | *653.3* | *2,307.3* | *1,496.8* | *1,886.3* | *148.6* | *512.5* | *616.7* | *434.7* | ***1,712.5*** |
| **Lãi cho vay & phải thu (`iss120`)** | 1,167.2 | 1,600.1 | 1,154.1 | 1,254.9 | 1,393.6 | 407.1 | 404.0 | 374.0 | 375.3 | **1,560.4** |
| Doanh thu môi giới (`iss42`) | 1,615.0 | 1,249.4 | 867.0 | 719.9 | 971.9 | 231.0 | 233.4 | 148.2 | 114.6 | **727.2** |
| Chi phí hoạt động (`isa4`) | -2,324.7 | -3,826.0 | -2,194.3 | -2,122.1 | -2,551.7 | -542.8 | -681.2 | -331.9 | -844.2 | **-2,400.1** |
| **Lợi nhuận gộp (`isa5`)** | 3,714.6 | 3,003.3 | 4,367.2 | 3,202.8 | 4,088.5 | 884.7 | 1,125.8 | 1,537.3 | 870.6 | **4,418.4** |
| Chi phí tài chính (`iss146`) | -445.8 | -1,141.6 | -1,488.8 | -681.7 | -1,124.8 | -337.7 | -348.8 | -352.2 | -358.8 | **-1,397.5** |
| LNTT (`isa16`) | 2,980.2 | 1,535.3 | 2,482.3 | 2,088.3 | 2,508.1 | 376.6 | 681.3 | 1,105.5 | 412.1 | **2,575.5** |
| Lợi ích CĐTS (`isa21`) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | **0.0** |
| **LNST CĐ mẹ (`isa22`)** | 2,382.9 | 1,220.3 | 2,022.3 | 1,718.4 | 2,022.1 | 342.0 | 545.3 | 882.6 | 329.5 | **2,099.4** |

**Nhận xét tăng trưởng & chất lượng doanh thu:**
- **Phục hồi lợi nhuận ổn định ở quy mô ~`2,000 tỷ/năm`:** Sau đáy `1,220.3 tỷ` (FY2022), `LNST CĐ mẹ` duy trì vùng `1,718 – 2,099 tỷ` suốt FY2023–Q3/2026 TTM (cao hơn đáng kể `VCI` `1,401.6 tỷ`).
- **Tách bạch 3 trụ cột doanh thu trong 9T/2026 (Lũy kế LNST `1,757.4 tỷ` = 86.9% FY2025):**
  1. **Tự doanh `FVTPL` là nguồn thu áp đảo (`56.1%` doanh thu):** Lãi `FVTPL` đạt **`3,826.1 tỷ TTM`**, nhưng lỗ `FVTPL` cũng lên tới **`-2,113.6 tỷ TTM`** (riêng Q3/2026 lỗ tăng vọt **`-702.4 tỷ`**, kéo `LNST` Q3 lao dốc **`-62.7% QoQ`** từ `882.6` về **`329.5 tỷ`**) — cho thấy **độ biến động lợi nhuận theo quý rất lớn**.
  2. **Lãi cho vay margin (`iss120`) đi ngang nhẹ:** Đạt **`1,560.4 tỷ TTM` (`22.9%` doanh thu)**, có xu hướng giảm nhẹ trong năm 2026 (`407.1 → 404.0 → 374.0 → 375.3 tỷ`) khi dư nợ margin bị thu hẹp để hạ đòn bẩy.
  3. **Môi giới (`iss42`) suy yếu mang tính cấu trúc:** Giảm mạnh từ `1,615.0 tỷ` (`26.7%` DT FY2021) xuống còn **`727.2 tỷ TTM` (`10.7%` DT)**. Riêng Q3/2026 chỉ còn **`114.6 tỷ` (`-50.9%` so với Q1/2026 `233.4 tỷ`)** — dấu hiệu mất thị phần đáng kể so với `SSI` và `VCI`.
- **Chi phí tài chính (`iss146`) được kiểm soát tốt:** Đi ngang quanh **`-337.7 → -358.8 tỷ/quý`** suốt 4 quý gần nhất nhờ chủ động thu hẹp dư nợ vay ngắn hạn.

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vòng quay Vốn

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 61.51% | 43.98% | 66.56% | 60.15% | 61.57% | 61.57% | 61.31% | 69.92% | **64.80%** |
| Biên EBIT (`ebitMargin`) | 56.53% | 38.42% | 60.00% | 51.63% | 54.44% | 54.44% | 54.83% | 63.66% | **58.18%** |
| Biên ròng (`afterTaxProfitMargin`) | 39.46% | 17.87% | 30.82% | 32.27% | 30.45% | 30.45% | 30.39% | 36.88% | **30.79%** |
| **`ROE`** | 34.94% | 10.03% | 13.04% | 9.49% | 9.96% | 9.96% | 10.59% | 12.80% | **9.82%** |
| **`ROA`** | 9.15% | 3.21% | 5.02% | 3.99% | 4.22% | 4.22% | 4.29% | 5.25% | **4.30%** |
| **`ROIC`** | 11.28% | 7.76% | 10.65% | 6.52% | 7.63% | 7.63% | 9.03% | 10.34% | **9.49%** |

**Điểm nhấn phân tích:**
- **Hiệu quả sử dụng vốn vượt `VCI` và bám sát `SSI`:** Với biên ròng TTM **`30.79%`**, **`ROE = 9.82%`** và **`ROIC = 9.49%`** (cao hơn `SSI` `9.44%` và `VCI` `7.77%`), việc thị trường định giá VND ở **`P/B = 0.79x`** cho thấy thị trường đang áp một **mức chiết khấu rủi ro (`risk discount`) đáng kể** lên chất lượng tài sản `FVTPL` và mảng môi giới của VND.

### 2.3. Chất lượng Tài sản, Cơ cấu Nguồn vốn & Đòn bẩy Tài chính

*Đơn vị: tỷ VND (trừ hệ số / %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 37,094.8 | 38,870.6 | 41,742.1 | 44,294.8 | 51,628.9 | 47,964.7 | 49,866.1 | **45,635.9** |
| Tiền & tương đương tiền (`bsa2`) | 2,701.6 | 2,556.7 | 4,862.0 | 881.2 | 1,622.1 | 1,426.1 | 1,325.7 | **1,194.6** |
| **Tài sản `FVTPL` (`bsa6`)** | 12,616.0 | 19,062.1 | 16,730.0 | 24,519.2 | 22,537.5 | 18,652.3 | 22,308.6 | **22,612.1** |
| **Các khoản cho vay / Margin (`bss215`)** | 15,473.5 | 9,060.8 | 10,285.8 | 10,343.6 | 14,319.1 | 12,683.3 | 12,859.0 | **12,231.9** |
| Tổng vay nợ ngắn hạn (`bsa56`) | 20,448.7 | 19,312.0 | 20,468.5 | 22,436.2 | 26,462.9 | 22,189.0 | 23,645.4 | **20,018.2** |
| VCSH hợp nhất (`bsa78`, `MI = 0`) | 9,822.5 | 14,514.7 | 16,507.8 | 19,715.1 | 20,902.9 | 21,448.2 | 21,432.1 | **21,761.6** |
| **`Margin / VCSH` (Trần pháp lý: 200%)** | **157.5%** | 62.4% | 62.3% | 52.5% | 68.5% | 59.1% | 60.0% | **56.2%** |
| **`FVTPL / VCSH`** | 128.4% | 131.3% | 101.3% | 124.4% | 107.8% | 87.0% | 104.1% | **103.9%** |
| `FVTPL / Tổng tài sản` | 34.0% | 49.0% | 40.1% | 55.4% | 43.7% | 38.9% | 44.7% | **49.5%** |
| `Tổng nợ phải trả / VCSH` (`debtToEquity`) | 2.78x | 1.68x | 1.53x | 1.25x | 1.47x | 1.24x | 1.33x | **1.10x** |
| **`Vay có lãi / VCSH` (`debtPerEquity`)** | 2.08x | 1.33x | 1.24x | 1.14x | 1.27x | 1.03x | 1.10x | **0.92x** |
| Thanh toán hiện hành (`currentRatio`) | 1.39x | 1.64x | 1.63x | 1.76x | 1.77x | 1.88x | 1.84x | **2.05x** |

**Đánh giá chất lượng tài sản & độ an toàn:**
1. **Đòn bẩy an toàn nhất trong nhóm 3 mã chứng khoán Watchlist:** Trong 9T/2026, VND chủ động thu gọn bảng cân đối, cắt giảm **`-6,444.7 tỷ` (`-24.4%`)** tổng vay nợ ngắn hạn từ `26,462.9` xuống **`20,018.2 tỷ`**, đưa **`Vay có lãi / VCSH` về `0.92x`** (thấp hơn `SSI` `1.32x` và `VCI` `1.34x`) và nâng `Current Ratio` lên **`2.05x`**.
2. **Dư địa Margin lớn nhất nhóm (`56.2%` VCSH vs trần 200%):** Dư nợ margin chỉ ở mức **`12,231.9 tỷ`**, còn dư địa pháp lý để mở rộng thêm **~31,291 tỷ VND** khi nhu cầu thị trường quay lại.
3. **Điểm watch-item trọng yếu (`FVTPL`):** Danh mục `FVTPL` vẫn neo ở mức **`22,612.1 tỷ` (`49.5%` tổng tài sản, `103.9%` VCSH)** — **cần kiểm tra thuyết minh BCTC FY2026** về tỷ trọng trái phiếu doanh nghiệp / chứng chỉ tiền gửi và tiến độ thu hồi các khoản phải thu/trái phiếu liên quan.

### 2.4. Định giá (`ex-MI`), Chính sách Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (`bsa210 = 0`, `isa21 = 0`):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = 2,099.4 tỷ / 1,522.30M = 1,379 VND` → **`P/E (ex-MI) = 11,250 / 1,379 = 8.16x`**.
  - `BVPS (ex-MI) = 21,761.6 tỷ / 1,522.30M = 14,295 VND` → **`P/B (ex-MI) = 11,250 / 14,295 = 0.79x`**.
- **Định giá lịch sử 5 năm (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (`2026-12-28`, ex-MI) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 2.72x | 22.80x | 8.35x | 17.99x | 10.34x | **12.44x** | **8.16x** *(chiết khấu `-34.4%`)* |
| `P/B` | 0.60x | 1.87x | 0.93x | 1.50x | 0.93x | **1.17x** | **0.79x** *(chiết khấu `-32.5%`)* |

  - *Nhận xét:* **`P/B = 0.79x`** chỉ cao hơn mức đáy khủng hoảng/cuối chu kỳ FY2021 (`0.60x`) và **rẻ hơn cả vùng đáy FY2023 & FY2025 (`0.93x`)**.
- **Chính sách cổ tức & lịch sử tăng vốn (`corporate_events`, 2021–2026):**

| Ngày GDKHQ (`ex_date`) | Loại sự kiện | Chi tiết |
| :---: | :--- | :--- |
| `2026-05-29` | Cổ tức tiền mặt | **500 VND/CP** (năm 2025) |
| `2025-06-24` | Cổ tức tiền mặt | **500 VND/CP** (năm 2024) |
| `2024-09-10` | Cổ tức tiền mặt | **500 VND/CP** (năm 2023) |
| `2024-05-29` | Cổ tức cổ phiếu | **5.0%** |
| `2022-03-10` | Quyền mua CP | Quyền mua **100.0%** |
| `2021-06-10` | Quyền mua CP | Quyền mua **100.0%** |
| `2021-04-12` | Cổ tức tiền mặt | **500 VND/CP** (năm 2020) |

  - *Nhận xét:* VND duy trì **cổ tức tiền mặt đều `500 VND/CP/năm`** (**yield `4.44%/năm`** tại giá `11,250`). Khác với `SSI` và `VCI` liên tục phát hành pha loãng trong 2025–2026, **số lượng CP của VND giữ nguyên ổn định ở `1,522.30M CP` suốt từ FY2024 đến Q3/2026**.
- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**

| Quỹ tổ chức (`fund_code`) | Số CP nắm giữ | Giá trị thị trường (tỷ VND) | Tỷ trọng danh mục |
| :--- | ---: | ---: | :---: |
| `PBIF` | 5,000 | 0.068 | 0.24% |

  - *Nhận xét:* Chỉ còn **1 quỹ** nắm giữ với tỷ trọng tượng trưng (`0.24%`) — cho thấy **dòng tiền tổ chức vẫn đứng ngoài** do thận trọng với rủi ro danh mục `FVTPL` / trái phiếu và sự suy yếu của mảng môi giới.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `VND` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **11,250** | 1,556.94 | **Sát đáy 52 tuần `11,200`** |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | **13,055 / 13,600 / 14,383 / 15,518** | 1,639 / 1,687 / 1,732 / 1,765 | Cách `MA20` **`-13.8%`**, `MA200` **`-27.5%`** (giảm rất dốc) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | **20,847 / 11,200** | 1,933 / 1,554 | Drawdown **`-46.04%`** từ đỉnh 52W |
| `RSI(14)` (SMA) | **27.03** | 22.06 | **Vùng quá bán sâu** |
| `ATR(14)` | **500 VND (4.44%)** | 24 pts (1.51%) | **Biến động cao gấp `2.9x` VNINDEX** |
| Lợi suất `1W` / `1M` / `3M` | **-12.11% / -17.58% / -19.64%** | -3.81% / -5.86% / -12.42% | Yếu nhất nhóm CK ở khung 1W (`-12.11%`) |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | **-36.08% / -40.49% / -41.98% / -35.96%** | -16.07% / -12.75% / -12.14% / +41.44% | **Underperform nặng (`-77.4%` vs VNINDEX trong 3Y)** |
| Thanh khoản TB 20 phiên | **120.01 tỷ VND/phiên** | — | Thanh khoản cao |
| Khối ngoại ròng `20D` / `60D` / `1Y` | **-65.54 / -13.42 / -721.31 tỷ** | — | Áp lực bán ngoại quay lại trong 20D gần nhất |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 12,760 | **13,423** | 14,242 | `13,072–13,774` (47.96%) | `11,200–12,760` (7.06%); `14,944–15,100` (1.68%) | Kháng cự ngắn dày đặc tại `13.1k–13.8k` (~48% KL) |
| **120D** | 12,622 | **13,491** | 16,730 | `13,096–13,886` (24.80%); `16,572–17,204` (17.67%); `14,360–14,992` (14.76%) | `11,200–12,780` (3.45%); `17,836–19,100` (4.29%); `15,308–15,624` (1.05%) | Cung kẹp 6 tháng phân tầng `13.1k–13.9k` & `16.6k–17.2k` |
| **250D** | 14,673 | **17,857** | 19,304 | `15,831–18,339` (50.69%); `13,322–13,708` (6.59%) | `19,883–20,847` (2.68%); `19,304–19,690` (1.93%); `11,200–12,744` (1.34%) | Kháng cự trung hạn lớn `15.8k–18.3k` (>50% KL 1Y) |
| **500D** | 12,517 | **14,275** | 20,189 | `15,714–18,590` (31.26%); `13,476–15,394` (20.76%); `22,746–23,705` (8.88%) | `24,024–26,581` (3.55%); `10,599–11,878` (2.07%); `12,198–12,517` (0.92%) | Vùng cân bằng 2Y `13.5k–18.6k` (~52% KL); dưới `12.5k` là `LVN` mỏng |

**Nhận xét Volume Profile:** Tại giá đóng cửa snapshot **`11,250 VND`** (`2026-12-28`), VND nằm **dưới toàn bộ `VAL` của 4 khung (`60D: 12,760`, `120D: 12,622`, `250D: 14,673`, `500D: 12,517`)** và rơi sâu vào **vùng `LVN` mỏng (`11,200–12,760` chỉ `7.06%` KL 60D; `11,200–12,744` chỉ `1.34%` KL 250D; `10,599–11,878` chỉ `2.07%` KL 500D)** — rất dễ trượt giá khi áp lực giải chấp xuất hiện. Ở chiều hồi phục, **`13,072–13,886`** (`HVN/POC 60D–120D`) là cản gần nhất.

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 13,250 | 13,400 | 13,200 | 13,350 | 5.48 | 72.94 | -5.18 |
| `2026-12-16` | 13,200 | 13,600 | 13,200 | 13,350 | 6.06 | 74.76 | +0.73 |
| `2026-12-17` | 13,400 | 13,450 | 13,300 | 13,300 | 3.25 | 43.46 | -2.53 |
| `2026-12-18` | 13,400 | 13,450 | 13,000 | 13,000 | 8.01 | 97.25 | -1.66 |
| `2026-12-21` | 13,050 | 13,100 | 12,800 | 12,800 | 9.51 | 113.33 | +4.05 |
| `2026-12-22` | 12,750 | 13,350 | 12,600 | 13,000 | 10.03 | 128.04 | **+16.04** |
| `2026-12-23` | 12,900 | 13,100 | 12,800 | 12,800 | 5.30 | 59.21 | +4.05 |
| `2026-12-24` | 12,600 | 12,800 | 12,000 | 12,100 | **14.88** | 163.29 | -4.00 |
| `2026-12-25` | 12,000 | 12,350 | 11,650 | 11,900 | **13.30** | 140.48 | **-12.84** |
| `2026-12-28` | 11,900 | 12,250 | 11,200 | 11,250 | **14.62** | 168.19 | -1.84 |

- **Đọc vị VSA & Cấu trúc cung–cầu:**
  1. **Tổng 10 phiên khối ngoại gần như cân bằng (`-3.19 tỷ`):** Giai đoạn `12-21 → 12-23` ngoại gom mạnh **`+24.14 tỷ`** (nổi bật `12-22`: **`+16.04 tỷ`** giúp giá bật lại `13,000`), nhưng ngay sau đó quay đầu **bán ròng 3 phiên liên tiếp `12-24 → 12-28` (`-18.68 tỷ`**, mạnh nhất `12-25`: **`-12.84 tỷ`**).
  2. **Ba phiên bán tháo liên tiếp (`12-24 → 12-28`):** Khối lượng duy trì cực cao **`13.3–14.9M CP/phiên` (`GTGD 140–168 tỷ`)**, kéo giá rơi `-12.11%` chỉ trong 1 tuần. Vì ngoại bán ròng rất nhỏ ở `12-28` (`-1.84 tỷ`), áp lực xuyên thủng đáy chủ yếu đến từ **lực bán giải chấp / cắt lỗ nội địa** không có cầu hấp thụ.
  3. **Áp lực ngắn hạn chưa chấm dứt:** Phiên `12-28` đóng cửa ở `11,250` (chỉ cách đáy ngày `11,200` đúng 1 bước giá). Cần chờ ít nhất 1–2 phiên **nến rút chân giữ vững `11,000` kèm `KL` co hẹp** trước khi đánh giá khả năng tạo đáy.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Theo dõi tạo đáy (`Watch Accumulation`):** **`11,000 – 11,250`** (đáy 52W `11,200`).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`12,955 – 13,735`** (`MA20` `13,055` & `POC 60D/120D`). Vượt `13,050` kèm `KL > 12M CP` mới xác nhận thoát nhịp giảm cấp tốc.
- **Mục tiêu trung hạn (Target):** **`13,800 – 14,600`** (`POC 500D`) → **`16,500 – 18,435`** (`POC 250D`).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`11,000`** kèm `KL > 15M CP`.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:**
   - **Tập trung rủi ro danh mục `FVTPL`:** Chiếm tới **`49.5%` tổng tài sản (`22,612.1 tỷ`, `103.9% VCSH`)**; lỗ `FVTPL` Q3/2026 đột biến (`-702.4 tỷ`) cho thấy lợi nhuận vẫn rất nhạy với thị trường vốn & trái phiếu.
   - **Môi giới thu hẹp mạnh:** Giảm `-50.9%` từ Q1 → Q3/2026 (`233.4 → 114.6 tỷ`), cần theo dõi khả năng giữ thị phần.
   - **Thiếu vắng dòng tiền tổ chức:** Chỉ còn **1 quỹ** nắm giữ (`PBIF`, `0.24%`), khiến lực đỡ khi thị trường bán tháo yếu hơn hẳn `SSI` (20 quỹ).
   - **Biến động giá cực lớn:** `ATR(14) = 4.44%` (`2.9x` VNINDEX), đang rơi thẳng đứng `-12.11%` trong 1W.
2. **Đề xuất vị thế (`SATELLITE` — Watchlist):**
   - **DUY TRÌ TRONG `WATCHLIST` (`is_active = true`, `group_type = 'SATELLITE'`).** Đây là cổ phiếu **chiết khấu giá trị sâu nhất (`P/B = 0.79x`, `P/E = 8.16x`, đòn bẩy `0.92x`, không pha loãng 2025–2026)** nhưng đi kèm rủi ro cấu trúc cao hơn `SSI` và `VCI`.
   - **Điều kiện giải ngân:** Ưu tiên thấp hơn `SSI` và `VCI` cho đến khi có **xác nhận tạo đáy trên `11,000`**, minh bạch thêm chất lượng `FVTPL` tại BCTC FY2026, và thị trường chung cải thiện chế độ (`market_regime_weekly`).

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/E (ex-MI) 8.16x`, `P/B (ex-MI) 0.79x` (giá `11,250`, yield `4.44%`) | **Active (`WATCHLIST / SATELLITE`)** | Nâng cấp đầy đủ chuẩn `06_thesis_report_guide.md` & mẫu `SSI.md` (FY2021–Q3/2026, 3 trụ cột DT, chất lượng TS, cổ tức, quỹ, VP 60–500D, VSA 10P) |
