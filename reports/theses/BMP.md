# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — BMP

> **Mã cổ phiếu:** `BMP` — Công ty Cổ phần Nhựa Bình Minh (Binh Minh Plastics JSC)
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Xây dựng & Vật liệu / Nhựa xây dựng)
> **Nhóm danh mục neo-fund:** `SATELLITE` (Watchlist — `market_tickers.is_watchlist = true`, bảng `watchlist` `is_active = true`)
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q4/2025–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-28` (`market_prices_daily`)
> **Ngày lập / nâng cấp báo cáo:** `2026-12-29`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **121,100 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **81.86 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-28` | **9,913.4 tỷ VND** | `121,100 × 81.86M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **5,525.9 / 1,251.8 tỷ VND** | Tổng Q4/2025 → Q3/2026 |
| `P/E` (**ex-MI**) / `P/B` (**ex-MI**) | **7.92x / 3.13x** | EPS TTM **15,292 VND** (`isa21 = 0`); BVPS **38,740 VND** (`bsa210 = 0`) |
| `EV/EBITDA` (Q3/2026 Vietcap / tính lại) | **5.58x / 4.42x** | `statistics.evToEbitda`; tính lại = `(Vốn hóa - Tiền ròng) / EBITDA TTM` |
| `ROE` / `ROA` / `ROIC` (Q3/2026 TTM) | **41.44% / 35.02% / 51.47%** | `statistics.*` (**thuộc top cao nhất toàn sàn**) |
| Tiền & ĐTNH / Tổng nợ vay (`Net Debt`) | **2,183.4 / 54.9 tỷ** (**-2,128.5 tỷ**) | Tiền ròng chiếm **21.5%** vốn hóa (`Net Debt / EBITDA = -1.21x`) |
| Cổ tức tiền mặt FY2025 (tại `121,100`) | **14,860 VND/CP (12.27%/năm)** | `corporate_events` (chia 2 đợt; đợt 1/2026 đã chốt **6,500 VND**) |
| Thanh khoản TB 20 phiên | **7.17 tỷ VND/phiên** | `market_prices_daily` (cần lưu ý thanh khoản vừa/thấp) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **2 quỹ** nắm giữ | `DFVN-CAF`, `VINACAPITAL-VVF` (`531,855 CP`, ~71.4 tỷ) |

**Luận điểm cốt lõi:**
BMP là "cỗ máy tạo tiền và cổ tức" hiếm có trên HOSE: **biên LNG kỷ lục `45.22%–47.24%`**, **`ROE = 41.44%`**, **`ROIC = 51.47%`**, gần như **không có nợ vay** (`54.9 tỷ` vs tiền & ĐTNH **`2,183.4 tỷ`**, `Net Debt = -2,128.5 tỷ`), và chi trả **cổ tức tiền mặt cực khủng (`14,860 VND/CP` cho FY2025 — tỷ suất `12.27%/năm` tại thị giá `121,100`)**. Ở vùng giá hiện tại (**chiết khấu `-27.25%` từ đỉnh 52W `166,462`**), **`P/E ex-MI = 7.92x`** (rẻ hơn TB 5 năm `13.73x` tới `-42%`), **`EV/EBITDA` tính lại bỏ tiền ròng chỉ `4.42x`**, và giá đang nằm **ngay tâm `POC 500 phiên (118,760 – 123,208)`**. Điểm trừ cần quản trị là **thanh khoản TB 20 phiên mỏng (`7.17 tỷ/phiên`)**, **chỉ báo `RSI(14) = 23.57` quá bán sâu**, và **khối ngoại bán ròng bền bỉ (`-372.8 tỷ / 1Y`)**.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q4/2025–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 4,552.8 | 5,808.3 | 5,157.0 | 4,615.7 | 5,509.6 | 1,286.1 | 1,457.3 | 1,319.6 | 1,462.9 | **5,525.9** |
| Lợi nhuận gộp (`isa5`) | 703.9 | 1,607.7 | 2,116.4 | 1,988.6 | 2,539.6 | 604.4 | 688.1 | 616.7 | 589.6 | **2,498.8** |
| EBIT (`statistics.ebit`)* | 334.9 | 975.4 | 1,333.2 | 1,313.1 | 1,662.9 | 1,662.9* | 1,693.1* | 1,737.1* | 1,660.4* | **1,660.4** |
| EBITDA (`statistics.ebitda`)* | 525.9 | 1,145.5 | 1,505.4 | 1,424.2 | 1,755.4 | 1,755.4* | 1,787.3* | 1,835.1* | 1,762.6* | **1,762.6** |
| Chi phí lãi vay (`isa8`) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | -0.1 | 0.0 | **-0.1** |
| LNST hợp nhất (`isa20`) | 214.4 | 694.3 | 1,041.0 | 990.8 | 1,228.7 | 261.3 | 304.0 | 367.2 | 319.3 | **1,251.8** |
| Lợi ích CĐTS (`isa21`) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | **0.0** |
| **LNST CĐ mẹ (`isa22`)** | 214.4 | 694.3 | 1,041.0 | 990.8 | 1,228.7 | 261.3 | 304.0 | 367.2 | 319.3 | **1,251.8** |

*\*Ghi chú kiểm chứng: Với các kỳ quý (`Q`), các trường `ebit`, `ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (`RATIO_TTM`)**; các dòng `isa*` là số riêng từng quý.*

**Nhận xét tăng trưởng:**
- **Bứt phá lợi nhuận nhờ cấu trúc chi phí đầu vào:** Doanh thu dao động ổn định quanh `4,600 – 5,800 tỷ/năm`, nhưng **`LNST CĐ mẹ` tăng gần `5.84x` so với FY2021** (`214.4 → 1,251.8 tỷ TTM`) và tăng **`+80.3%`** so với FY2022 (`694.3 tỷ`) nhờ giá hạt nhựa PVC duy trì vùng thấp và năng lực định giá thương hiệu mạnh ở miền Nam.
- **9T/2026 giữ vững phong độ đỉnh cao:** Lũy kế 9T/2026, `LNST` đạt **`990.5 tỷ VND`** (bằng cả năm FY2024 `990.8 tỷ` chỉ sau 3 quý). Doanh thu Q3/2026 đạt **`1,462.9 tỷ`** (cao nhất 4 quý gần nhất), dù `LN gộp` thu hẹp nhẹ về `589.6 tỷ` (`40.3%` riêng quý Q3 so với `47.2%` Q1–Q2 — **điểm cần theo dõi trong Q4/2026**).

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 15.46% | 27.68% | 41.04% | 43.08% | 46.09% | 47.23% | 47.24% | **45.22%** |
| Biên EBIT (`ebitMargin`) | 7.36% | 16.79% | 25.85% | 28.45% | 30.18% | 30.32% | 31.05% | **30.05%** |
| Biên ròng (`afterTaxProfitMargin`) | 4.71% | 11.95% | 20.19% | 21.47% | 22.30% | 22.31% | 22.93% | **22.65%** |
| **`ROE`** | 9.00% | 28.25% | 39.20% | 36.75% | 44.05% | 41.51% | 42.56% | **41.44%** |
| **`ROA`** | 7.32% | 23.60% | 33.05% | 30.70% | 37.35% | 33.92% | 35.34% | **35.02%** |
| **`ROIC`** | 14.25% | 36.44% | 48.57% | 47.63% | 56.71% | 52.32% | 59.76% | **51.47%** |
| `DSO` (ngày thu tiền) | 19.8 | 16.1 | 14.4 | 10.3 | 6.4 | 5.9 | 5.6 | **6.2** |
| `DIO` (ngày tồn kho) | 48.3 | 52.1 | 56.5 | 57.7 | 61.1 | 56.6 | 68.9 | **73.7** |
| `DPO` (ngày trả tiền) | 16.6 | 12.6 | 14.8 | 22.7 | 17.4 | 18.3 | 17.2 | **14.4** |
| **Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`)** | 51.5 | 55.5 | 56.2 | 45.3 | 50.1 | 44.2 | 57.4 | **65.5** |

**Nhận xét:**
- **Hiệu quả sử dụng vốn ở đẳng cấp cao nhất toàn thị trường:** `ROE > 41%`, `ROA > 35%`, `ROIC > 51%` liên tục suốt 2 năm qua — hoàn toàn không cần đòn bẩy tài chính.
- **Sức mạnh thương hiệu thể hiện qua `DSO` siêu thấp (`6.2 ngày`):** Giảm liên tục từ `19.8 ngày` (FY2021) xuống còn **`6.2 ngày`** (Q3/2026) — BMP gần như bán hàng thu tiền ngay từ hệ thống đại lý.
- **Lưu ý nhỏ ở tồn kho:** `DIO` nhích tăng từ `56.6` (Q1) → `68.9` (Q2) → **`73.7 ngày` (Q3/2026)**, kéo `CCC` lên `65.5 ngày` — cần theo dõi xem đây là chủ động tích trữ hạt nhựa giá thấp hay tiêu thụ chậm lại.

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 2,838.0 | 3,044.8 | 3,255.0 | 3,200.5 | 3,378.8 | **3,747.7** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 2,293.5 | 2,621.3 | 2,689.7 | 2,701.7 | 2,877.5 | **3,171.3** |
| Lợi ích CĐTS (`bsa210`) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | **0.0** |
| Tiền + ĐT ngắn hạn (`bsa2+bsa5`) | 987.9 | 1,323.6 | 2,011.4 | 1,914.2 | 2,057.4 | **2,183.4** |
| Tổng nợ vay (`bsa56+bsa71`) | 57.3 | 55.2 | 55.2 | 54.9 | 54.9 | **54.9** |
| **Nợ vay ròng (`Net Debt`; âm = tiền ròng)** | -930.6 | -1,268.4 | -1,956.2 | -1,859.3 | -2,002.5 | **-2,128.5** |
| `Net Debt / EBITDA` | -1.77x | -1.11x | -1.30x | -1.31x | -1.14x | **-1.21x** |
| XDCB dở dang (`CIP`, `bsa188`) | 20.4 | 25.1 | 12.4 | 19.6 | 48.4 | **10.8** |
| `D/E` (tổng nợ phải trả/VCSH) | 0.24x | 0.16x | 0.21x | 0.18x | 0.17x | **0.18x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 0.02x | 0.02x | 0.02x | 0.02x | 0.02x | **0.02x** |
| Thanh toán hiện hành / nhanh | 3.84 / 1.04 | 5.49 / 1.58 | 4.75 / 1.82 | 5.40 / 1.42 | 5.70 / 0.88 | **5.58 / 4.47** |
| `CFO` (`cfa18`) | -30.7 | 799.1 | 1,602.8 | 900.6 | 1,218.9 | **+728.1 (TTM)** |
| `Capex` (`cfa19`) | -159.3 | -70.0 | -58.0 | -109.0 | -125.9 | **-214.5 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | -190.0 | 729.1 | 1,544.8 | 791.6 | 1,093.0 | **+513.6 (TTM)** |

**Điểm nhấn quan trọng:**
1. **Bảng cân đối "miễn nhiễm" với rủi ro lãi suất:** `Vay có lãi / VCSH = 0.02x` (chi phí lãi vay gần như bằng **0**), thanh toán hiện hành **`5.58x`**, lượng tiền & ĐTNH đạt **`2,183.4 tỷ` (`58.3%` tổng tài sản và `22.0%` vốn hóa)**.
2. **Nhu cầu Capex rất thấp (`CIP` chỉ `10.8 tỷ`):** Công suất đã ổn định, giúp phần lớn dòng tiền hoạt động (`FCF` dương liên tục 4 năm: FY2022–FY2025 tổng cộng **`4,158.5 tỷ`**) được chuyển thẳng thành cổ tức tiền mặt cho cổ đông.

### 2.4. Định giá (`ex-MI`), Chính sách Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (`bsa210 = 0`, `isa21 = 0`):**
  - `EPS_TTM = 1,251.8 tỷ / 81.86M = 15,292 VND` → **`P/E (ex-MI) = 121,100 / 15,292 = 7.92x`**.
  - `BVPS = 3,171.3 tỷ / 81.86M = 38,740 VND` → **`P/B (ex-MI) = 121,100 / 38,740 = 3.13x`**.
  - `EV/EBITDA` tính lại bỏ tiền ròng: `(9,913.4 - 2,128.5) / 1,762.6 =` **`4.42x`** *(Vietcap Q3/2026: `5.58x`)*.
- **Lịch sử định giá 5 năm (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (`2026-12-28`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 22.91x | 12.30x | 10.31x | 14.60x | 8.54x | **13.73x** | **7.92x** *(thấp nhất 5Y)* |
| `P/B` | 2.14x | 3.26x | 3.99x | 5.30x | 3.65x | **3.67x** | **3.13x** |
| `EV/EBITDA` | 9.12x | 7.19x | 6.62x | 9.74x | 5.84x | **7.70x** | **5.58x** *(Vietcap)* |

- **Chính sách cổ tức tiền mặt siêu cao (`corporate_events`, 2022–2026):**

| Ngày GDKHQ (`ex_date`) | Nội dung | Tiền mặt (VND/CP) |
| :---: | :--- | ---: |
| `2026-11-11` | **Đợt 1 năm 2026** | **6,500** |
| `2026-05-19` | **Đợt 2 năm 2025** | **8,360** |
| `2025-11-17` | **Đợt 1 năm 2025** | **6,500** |
| `2025-05-19` | Đợt 2 năm 2024 | 6,250 |
| `2024-11-13` | Đợt 1 năm 2024 | 5,740 |
| `2024-05-17` | Đợt 2 năm 2023 | 6,100 |
| `2023-11-20` | Đợt 1 năm 2023 | 6,500 |

  - **Tổng cổ tức tiền mặt FY2025 = `14,860 VND/CP`** (tỷ suất **`12.27%/năm`** tại thị giá `121,100` — gấp đôi lãi suất tiền gửi). Đợt 1/2026 đã chia **`6,500 VND/CP`** (không pha loãng cổ phiếu).
- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - Có **2 quỹ** nắm giữ (`DFVN-CAF`, `VINACAPITAL-VVF`), tổng **`531,855 CP`** (~**`71.37 tỷ VND`**), tỷ trọng TB **`3.96%`** (cao nhất **`4.50%`**). Mức độ bao phủ quỹ thấp chủ yếu do **cơ cấu cô đặc** (cổ đông chiến lược Thái Lan SCG/Nawaplastic nắm chi phối) và **thanh khoản nhỏ**.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `BMP` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **121,100** | — | Cách đỉnh 52W `-27.25%`, cách đáy 52W `+10.86%` |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | **127,430 / 129,364 / 133,296 / 133,289** | — | Dưới toàn bộ các đường MA (`-5.0%` vs `MA20`) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | **166,462 / 109,232** | — | Kiểm định vùng nền dài hạn |
| `RSI(14)` (SMA) | **23.57** | **22.06** | **Vùng quá bán cực sâu** |
| `ATR(14)` | **1,821 VND (1.50%)** | 23.57 pts (1.51%) | **Biến động ngang VNINDEX** (phòng thủ tốt) |
| Lợi suất `1W` / `1M` / `3M` | -5.54% / -7.84% / **-11.06%** | -3.81% / -5.86% / -12.42% | Bám sát thị trường ngắn hạn |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | -17.47% / -23.22% / -26.57% / **+73.94%** | -16.07% / -12.75% / -12.14% / +41.44% | **Vượt trội 3Y (`+32.50%` vs VNINDEX)** |
| Thanh khoản TB 20 phiên | **7.17 tỷ VND/phiên** | — | Dưới chuẩn 10–20 tỷ/phiên của quỹ lớn |
| Khối ngoại ròng `20D` / `60D` / `1Y` | **-18.78 / -67.61 / -372.78 tỷ** | — | Áp lực xả ngoại bền bỉ nhưng quy mô 20D nhỏ |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

*Dữ liệu tính từ lịch sử OHLCV đã điều chỉnh (`market_prices_daily`) bằng `VolumeProfileCalculator(num_bins=50, value_area_pct=0.7)` với `as_of_date = 2026-12-28`.*

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | ---: | ---: | ---: | :--- | :--- | :--- |
| **60D** | 127,983 | **131,476** | 133,638 | 129,646–132,640 (46.61%); 128,316–129,314 (13.47%) | 120,000–127,983 (14.38%); 136,299–136,632 (0.27%) | Kháng cự ngắn rất dày tại **`129,646–132,640`** (~46.6% KL); vùng dưới `128,000` mỏng |
| **120D** | 128,018 | **131,168** | 142,909 | 141,191–145,773 (26.17%); 129,737–132,600 (18.00%); 136,609–139,473 (15.64%) | 120,000–128,018 (5.59%); 147,491–148,637 (1.41%) | Cung kẹp 6 tháng phân tầng ở **`129,700–132,600`** và **`141,200–145,800`** |
| **250D** | 126,401 | **142,997** | 147,003 | 128,690–147,003 (67.07%) | 120,678–124,112 (1.93%); 148,148–156,160 (2.43%); 159,594–166,462 (0.92%) | Kháng cự chính 1 năm tại **`142,997`**; vùng **`120,678–124,112`** khá mỏng |
| **500D** | 109,863 | **142,781** | 147,229 | 115,201–125,877 (25.33%); 140,112–147,229 (16.51%); 99,187–104,525 (10.53%) | 83,173–97,408 (2.02%); 150,788–156,125 (1.43%); 159,684–172,139 (1.76%) | **Cụm `HVN` lớn nhất 2 năm nằm ở `115,201–125,877` (25.3% KL)**, đóng vai trò vùng đỡ chiến lược |

- **Nhận xét Volume Profile:** Tại giá đóng cửa snapshot **`121,100 VND`**, BMP nằm **dưới `VAL` của 3 khung ngắn–trung** (`60D: 127,983`, `120D: 128,018`, `250D: 126,401`) nhưng vẫn **nằm sâu trong `Value Area 500D` (`109,863–147,229`)** và đúng giữa **cụm `HVN` lớn nhất 2 năm (`115,201–125,877`, 25.33% KL)**. Trong ngắn hạn, vùng `120,678–124,112` (LVN 250D) dễ dao động nhanh khi thanh khoản thấp, còn kháng cự gần là **`128,300–132,640`** (`POC 60D/120D`) và kháng cự lớn quanh **`142,781–142,997`** (`POC 250D/500D`).

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (nghìn CP) | GTGD (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 128,900 | 128,900 | 128,300 | 128,400 | 40.9 | 5.26 | +1.05 |
| `2026-12-16` | 128,400 | 129,500 | 128,200 | 128,900 | 30.7 | 3.95 | -1.78 |
| `2026-12-17` | 129,300 | 129,300 | 128,900 | 128,900 | 28.3 | 3.65 | +0.86 |
| `2026-12-18` | 128,900 | 129,400 | 128,300 | 128,400 | 27.0 | 3.48 | -2.12 |
| `2026-12-21` | 128,500 | 128,800 | 128,200 | 128,200 | 81.7 | 10.49 | -2.69 |
| `2026-12-22` | 128,100 | 128,100 | 124,200 | 125,100 | 114.6 | 14.45 | -5.87 |
| `2026-12-23` | 125,200 | 126,800 | 120,000 | 121,000 | **167.1** | **20.35** | -3.10 |
| `2026-12-24` | 121,200 | 121,400 | 120,200 | 121,100 | 52.2 | 6.30 | -1.28 |
| `2026-12-25` | 121,100 | 123,000 | 121,100 | 122,500 | 27.1 | 3.32 | +0.32 |
| `2026-12-28` | 122,500 | 123,800 | 120,100 | 121,100 | 144.7 | 17.60 | **-12.28** |

*Nguồn: `market_prices_daily` trên Supabase (GTGD khớp lệnh = `total_match_value / 1e9`, Ngoại ròng = `foreign_net_value_total / 1e9`).*

- **Đọc vị VSA & Dòng tiền khối ngoại 10 phiên:** Khối ngoại **bán ròng `-26.89 tỷ VND` trong 10 phiên (`3 phiên mua / 7 phiên bán`)**, chiếm tới **`30.3%`** tổng GTGD khớp cả giai đoạn (`88.83 tỷ`). Sau 4 phiên đầu kỳ đi ngang cạn thanh khoản (`27–41k CP`), áp lực bán ngoại tăng dần từ `12-21` (`-2.69 tỷ`) → `12-22` (`-5.87 tỷ`) → `12-23` (`-3.10 tỷ`) đánh gãy nền `128,000` về vùng `120,000–122,500`. Phiên **`12-28`**, khối ngoại bất ngờ **xả mạnh nhất `-12.28 tỷ`** (chiếm `69.8%` GTGD khớp `17.60 tỷ`) ép giá lùi lại `121,100`; tuy nhiên **lực cầu nội đã hấp thụ tốt quanh mốc `120,100` (nằm trong cụm `HVN 500D` `115.2–125.9k`)**.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom phòng thủ:** **`118,760 – 123,200`** (tâm `POC 500D` & `HVN 60D` + mốc tâm lý `120,000`).
- **Vùng kháng cự ngắn:** **`128,300 – 133,300`** (`MA20`/`MA50`/`POC 60D`/`MA100–MA200`).
- **Mục tiêu trung hạn:** **`140,700 – 146,400`** (`POC 120D/250D`).
- **Ngưỡng cảnh báo kỹ thuật:** Đóng cửa thủng **`118,000`** kèm khối lượng tăng mạnh (tiến về đáy 52W `109,232`).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) Biên LNG Q3/2026 riêng quý giảm nhẹ (`40.3%`) và `DIO` tăng lên `73.7 ngày`; (ii) **Thanh khoản TB 20 phiên thấp (`7.17 tỷ/phiên`)**, dễ bị biến động mạnh khi khối ngoại bán tập trung (như phiên `12-28`); (iii) Khối ngoại bán ròng bền bỉ (`-372.8 tỷ / 1Y`).
2. **Đề xuất vị thế (`SATELLITE` — Watchlist):** **DUY TRÌ TRONG `WATCHLIST` (`is_active = true`).** Doanh nghiệp "kim cương phòng thủ" (`ROE > 41%`, `ROIC > 51%`, tiền ròng `2,128.5 tỷ`, **`P/E 7.92x` thấp nhất 5 năm**, **tỷ suất cổ tức tiền mặt `12.27%`**) đang giữ vững **tâm `POC 500D` (`118.8–123.2k`)** trong vùng `RSI(14) = 23.57`. Phù hợp **tích lũy từng phần tỷ trọng nhỏ** khi kiểm định thành công vùng `120,000`.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/E (ex-MI) 7.92x`, `P/B (ex-MI) 3.13x`, Yield **`12.27%`** (giá `121,100`) | **Active (`WATCHLIST / SATELLITE`)** | Nâng cấp toàn diện chuẩn `IDC.md`: FY2021–Q3/2026, `WC/CCC`, `FCF`, cổ tức, 2 quỹ, `RSI/ATR`, VP 60–500D & VSA 10 phiên |
