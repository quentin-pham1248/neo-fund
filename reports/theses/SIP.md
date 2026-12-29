# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — SIP

> **Mã cổ phiếu:** `SIP` — Công ty Cổ phần Đầu tư Sài Gòn VRG (Saigon VRG Investment Corp)
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Bất động sản Khu công nghiệp & Tiện ích điện/nước KCN)
> **Nhóm danh mục neo-fund:** `SATELLITE` (Watchlist — `market_tickers.is_watchlist = true`, bảng `watchlist` `is_active = true`)
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q4/2025–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-28` (`market_prices_daily`)
> **Ngày lập / nâng cấp báo cáo:** `2026-12-29`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **41,500 VND** | `market_prices_daily` (**sát đáy 52W `41,046`**) |
| Số CP lưu hành (Q3/2026) | **242.11 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-28` | **10,047.7 tỷ VND** | `41,500 × 242.11M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **9,294.9 / 1,399.0 tỷ VND** | Tổng Q4/2025 → Q3/2026 |
| `P/E` (**ex-MI**) / `P/B` (**ex-MI**) | **7.18x / 1.94x** | EPS TTM **5,778 VND** (`isa21 = 144.6 tỷ`); BVPS **21,379 VND** (`bsa210 = 568.4 tỷ`) |
| `EV/EBITDA` (Q3/2026 Vietcap / tính lại) | **9.25x / 1.01x** | `statistics.evToEbitda`; *(bỏ tiền ròng: EV chỉ `1,734.3 tỷ`!)* |
| `ROE` / `ROA` / `ROIC` (Q3/2026 TTM) | **27.10% / 4.69% / 11.29%** | `statistics.*` |
| Tiền & ĐTNH / Tổng nợ vay (`Net Debt`) | **13,807.6 / 5,494.2 tỷ** (**-8,313.4 tỷ**) | **Tiền ròng chiếm `82.7%` vốn hóa thị trường** |
| Cổ tức tiền mặt FY2025 (tại `41,500`) | **5,000 VND/CP (12.05%/năm)** | `corporate_events` (đợt 1/2026 đã chốt **4,500 VND**) |
| Thanh khoản TB 20 phiên | **3.41 tỷ VND/phiên** | `market_prices_daily` (**thanh khoản rất mỏng**) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **1 quỹ** nắm giữ | `TBLF` (`24,500 CP`, ~1.02 tỷ, tỷ trọng `1.62%`) |

**Luận điểm cốt lõi:**
SIP là doanh nghiệp BĐS KCN & tiện ích điện/nước sở hữu **bảng cân đối "pháo đài tiền mặt" độc nhất vô nhị trên sàn**: lượng tiền & ĐTNH vọt lên **`13,807.6 tỷ VND`** (tăng `2.34x` so với cuối FY2025 `5,912.3 tỷ`), tạo ra **tiền ròng `8,313.4 tỷ VND` — tương đương `82.7%` toàn bộ vốn hóa thị trường (`10,047.7 tỷ`)**. Hoạt động kinh doanh tăng trưởng cực kỳ ổn định suốt 5 năm (`Doanh thu` CAGR **`+11.4%/năm`**, `LNST CĐ mẹ` tăng lên **`1,399.0 tỷ TTM`**, `ROE = 27.10%`, `FCF TTM = +1,191.1 tỷ`). Cổ tức tiền mặt bùng nổ (**FY2025 `5,000 VND/CP` — yield `12.05%`**, đợt 1/2026 đã chốt **`4,500 VND/CP`**). Ở giá **`41,500 VND`** (`P/E ex-MI = 7.18x`, `P/B ex-MI = 1.94x`, **EV thực chất sau khi trừ tiền ròng chỉ ~`1,734 tỷ` = `1.01x EBITDA`!**), biên an toàn dài hạn là rất lớn — rào cản duy nhất là **thanh khoản TB 20 phiên quá mỏng (`3.41 tỷ/phiên`)**.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q4/2025–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 5,577.6 | 6,034.5 | 6,676.5 | 7,801.2 | 8,596.2 | 2,291.9 | 2,164.8 | 2,412.4 | 2,425.8 | **9,294.9** |
| Lợi nhuận gộp (`isa5`) | 772.9 | 901.1 | 930.4 | 1,095.1 | 1,343.4 | 366.0 | 357.0 | 363.6 | 351.6 | **1,438.2** |
| EBIT (`statistics.ebit`)* | 673.9 | 794.0 | 821.7 | 985.0 | 1,171.2 | 1,171.2* | 1,188.6* | 1,252.4* | 1,269.0* | **1,269.0** |
| EBITDA (`statistics.ebitda`)* | 871.3 | 1,034.7 | 1,160.7 | 1,370.3 | 1,593.1 | 1,593.1* | 1,619.3* | 1,686.2* | 1,712.7* | **1,712.7** |
| Chi phí lãi vay (`isa8`) | -9.7 | -26.6 | -64.1 | -76.8 | -161.7 | -44.7 | -55.2 | -67.4 | -88.8 | **-256.1** |
| LNST hợp nhất (`isa20`) | 908.5 | 1,009.9 | 1,003.7 | 1,278.8 | 1,467.1 | 365.3 | 356.6 | 450.4 | 371.3 | **1,543.6** |
| Lợi ích CĐTS (`isa21`) | 73.1 | 32.7 | 76.8 | 108.7 | 144.2 | 44.3 | 22.5 | 50.9 | 26.9 | **144.6** |
| **LNST CĐ mẹ (`isa22`)** | 835.4 | 977.2 | 926.9 | 1,170.2 | 1,322.9 | 321.0 | 334.1 | 399.5 | 344.4 | **1,399.0** |

*\*Ghi chú kiểm chứng: Với các kỳ quý (`Q`), các trường `ebit`, `ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (`RATIO_TTM`)**; các dòng `isa*` là số riêng từng quý.*

**Nhận xét tăng trưởng:**
- **Đà tăng trưởng đều như đồng hồ suốt 5 năm:** Doanh thu tăng liên tục từ `5,577.6 tỷ` (FY2021) → `6,034.5` → `6,676.5` → `7,801.2` → `8,596.2` (FY2025) → **`9,294.9 tỷ` TTM Q3/2026** (+8.1% so với FY2025).
- **`EBITDA` mở rộng không ngừng:** Tăng từ `871.3 tỷ` (FY2021) lên gần gấp đôi **`1,712.7 tỷ` TTM Q3/2026** nhờ nguồn thu điện/nước tiện ích KCN có tính định kỳ cao.
- **Chi phí lãi vay (`isa8`) tăng nhưng vẫn rất an toàn:** TTM là `-256.1 tỷ` (Q3/2026: `-88.8 tỷ` vs Q1/2026 `-55.2 tỷ`), bù đắp trọn vẹn bởi doanh thu tài chính từ kho tiền gửi khổng lồ `13,807.6 tỷ`.

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 13.86% | 14.93% | 13.94% | 14.04% | 15.63% | 15.65% | 15.96% | **15.47%** |
| Biên EBIT (`ebitMargin`) | 12.08% | 13.16% | 12.31% | 12.63% | 13.63% | 13.48% | 13.76% | **13.65%** |
| Biên ròng (`afterTaxProfitMargin`) | 16.29% | 16.74% | 15.03% | 16.39% | 17.07% | 16.12% | 17.07% | **16.61%** |
| **`ROE`** | 27.50% | 31.41% | 27.22% | 29.60% | 27.87% | 25.57% | 27.66% | **27.10%** |
| **`ROA`** | 4.84% | 5.31% | 4.63% | 5.08% | 4.92% | 4.57% | 4.88% | **4.69%** |
| **`ROIC`** | 17.95% | 18.25% | 14.38% | 11.64% | 11.02% | 10.97% | 11.51% | **11.29%** |
| `DSO` (ngày thu tiền) | 15.5 | 15.2 | 17.0 | 17.9 | 17.7 | 18.6 | 19.2 | **20.3** |
| `DIO` (ngày tồn kho) | 33.2 | 32.5 | 28.9 | 20.0 | 14.8 | 14.0 | 11.1 | **9.0** |
| `DPO` (ngày trả tiền) | 13.0 | 14.5 | 15.8 | 13.0 | 9.7 | 10.8 | 10.9 | **11.0** |
| **Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`)** | 35.8 | 33.1 | 30.1 | 24.9 | 22.7 | 21.8 | 19.4 | **18.3** |

**Nhận xét:**
- **Biên lợi nhuận ròng (`16.61%`) cao hơn biên LNG (`15.47%`)!** Đây là đặc trưng hiếm có của SIP do doanh thu tài chính (tiền lãi gửi ngân hàng từ khoản **người mua trả tiền trước thuê đất KCN 1 lần**) vượt xa chi phí quản lý và lãi vay.
- **Vòng quay vốn lưu động siêu nhanh (`CCC = 18.3 ngày`, cải thiện liên tục từ `35.8 ngày` FY2021):** Hoàn toàn trái ngược với IDC (`CCC = 329.2 ngày` do kết chuyển tồn kho Q2–Q3/2026), SIP duy trì `DIO` chỉ **`9.0 ngày`**.

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 17,817.3 | 19,003.4 | 21,060.4 | 25,052.9 | 28,670.2 | **31,223.1** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 3,297.9 | 3,660.8 | 4,028.1 | 4,867.8 | 5,814.0 | **5,744.4** |
| Lợi ích CĐTS (`bsa210`) | 320.7 | 416.0 | 461.3 | 528.1 | 661.3 | **568.4** |
| **VCSH CĐ mẹ (`bsa78 - bsa210`)** | 2,977.2 | 3,244.8 | 3,566.8 | 4,339.7 | 5,152.7 | **5,176.0** |
| **Tiền + ĐT ngắn hạn (`bsa2+bsa5`)** | 4,432.8 | 4,213.7 | 3,967.9 | 5,890.0 | 5,912.3 | **13,807.6** |
| Tổng nợ vay (`bsa56+bsa71`) | 456.8 | 690.4 | 1,685.9 | 3,597.8 | 4,817.5 | **5,494.2** |
| **Nợ vay ròng (`Net Debt`; âm = tiền ròng)** | -3,976.0 | -3,523.3 | -2,282.0 | -2,292.2 | -1,094.8 | **-8,313.4** |
| `Net Debt / EBITDA` | -4.56x | -3.41x | -1.97x | -1.67x | -0.69x | **-4.85x** |
| XDCB dở dang (`CIP`, `bsa188`) | 2,488.5 | 2,539.2 | 2,271.2 | 2,307.2 | 2,157.9 | **2,205.6** |
| `D/E` (tổng nợ phải trả/VCSH)* | 4.40x | 4.19x | 4.23x | 4.15x | 3.93x | **4.44x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 0.14x | 0.19x | 0.42x | 0.74x | 0.83x | **0.96x** |
| Thanh toán hiện hành / nhanh | 5.77 / 3.11 | 4.84 / 2.32 | 2.84 / 1.46 | 2.88 / 1.37 | 2.86 / 1.78 | **2.82 / 2.80** |
| `CFO` (`cfa18`) | 805.3 | 1,206.4 | -797.7 | 621.2 | 2,439.8 | **+1,929.2 (TTM)** |
| `Capex` (`cfa19`) | -756.3 | -1,063.2 | -1,296.4 | -634.3 | -561.1 | **-738.1 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | 49.0 | 143.2 | -2,094.1 | -13.1 | 1,878.7 | **+1,191.1 (TTM)** |
| **Khả năng trả lãi (`ICR = EBIT / |Lãi vay|`)** | 69.5x | 29.8x | 12.8x | 12.8x | 7.24x | **4.96x** |

*\*Ghi chú kế toán đặc thù BĐS KCN: `D/E = 4.44x` chủ yếu đến từ **Doanh thu chưa thực hiện dài hạn** (tiền khách thuê đất KCN đã trả trước nhiều năm — không phải nợ vay chịu lãi!).*

**Điểm nhấn quan trọng:**
1. **Tiền ròng tăng bùng nổ lên `-8,313.4 tỷ` (`Net Debt / EBITDA = -4.85x`):** Riêng trong Q1/2026, khoản mục `Tiền & ĐT ngắn hạn` nhảy vọt từ `5,912.3 tỷ` lên `11,537.9 tỷ` và tiếp tục đạt **`13,807.6 tỷ` ở Q3/2026** (có thể do phân loại lại tiền gửi có kỳ hạn từ dài hạn sang ngắn hạn — vẫn cần kiểm tra thuyết minh BCTC FY2026).
2. **`FCF` TTM đạt `+1,191.1 tỷ VND` (mạnh hơn nhiều so với IDC `-475.7 tỷ`)**, dù riêng quý Q3/2026 `CFO` tạm âm `-462.2 tỷ`.

### 2.4. Định giá (`ex-MI`), Chính sách Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích CĐTS):**
  - `EPS_TTM (ex-MI) = 1,399.0 tỷ / 242.11M = 5,778 VND` → **`P/E (ex-MI) = 41,500 / 5,778 = 7.18x`**.
  - `BVPS (ex-MI) = (5,744.4 - 568.4) / 242.11M = 21,379 VND` → **`P/B (ex-MI) = 41,500 / 21,379 = 1.94x`** (`MI` chiếm **9.89%** VCSH).
  - `EV/EBITDA` tính lại bỏ tiền ròng: `(10,047.7 - 8,313.4) / 1,712.7 =` **`1.01x`** *(Vietcap Q3/2026: `9.25x` do tính cả nợ thuê/khác hoặc chưa trừ hết ĐTNH)*.
- **Lịch sử định giá 5 năm (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (`2026-12-28`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 8.10x | 6.39x | 17.54x | 10.15x | 8.03x | **10.04x** | **7.18x** *(chiết khấu `-28.5%`)* |
| `P/B` | 2.12x | 1.78x | 4.24x | 2.55x | 1.98x | **2.53x** | **1.94x** *(sát đáy 5Y)* |
| `EV/EBITDA` | 6.86x | 5.83x | 13.75x | 10.24x | 8.88x | **9.11x** | **9.25x** *(Vietcap)* |

- **Chính sách cổ tức bùng nổ (`corporate_events`, 2022–2026):**

| Ngày GDKHQ (`ex_date`) | Loại | Chi tiết |
| :---: | :--- | :--- |
| `2026-11-19` | **Tiền mặt (Đợt 1/2026)** | **4,500 VND/CP** *(tăng mạnh so với đợt 1/2025!)* |
| `2026-05-14` | **Tiền mặt (Đợt 2/2025)** | **4,000 VND/CP** |
| `2025-11-19` | Tiền mặt (Đợt 1/2025) | 1,000 VND/CP |
| `2025-07-14` | **Cổ phiếu** | **15.0%** |
| `2025-05-15` | Tiền mặt (Đợt 2/2024) | 700 VND/CP |
| `2024-12-12` | Tiền mặt (Đợt 1/2024) | 1,000 VND/CP |
| `2024-07-10` | **Cổ phiếu** | **15.0%** |
| `2023-09-07` | **Cổ phiếu** | **45.0%** |

  - **Tổng cổ tức tiền mặt FY2025 = `5,000 VND/CP`** (**tỷ suất `12.05%/năm`** tại giá `41,500`) + **CP `15%`**! Đặc biệt đợt 1/2026 vừa tăng vọt lên **`4,500 VND/CP`** (gấp `4.5x` đợt 1/2025), báo hiệu chính sách phân phối tiền mặt rất hào phóng trong năm 2026–2027.
- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - Hiện chỉ có **1 quỹ** nắm giữ (`TBLF`, **`24,500 CP`**, ~`1.02 tỷ VND`, tỷ trọng `1.62%`) — thấp chủ yếu do **thanh khoản giao dịch cực mỏng (`3.41 tỷ/phiên`)** khiến các quỹ lớn khó tiếp cận.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `SIP` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **41,500** | — | Cách đáy 52W chỉ **`+1.11%`**, cách đỉnh 52W `-26.91%` |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | **42,183 / 43,525 / 44,206 / 45,891** | — | Dưới toàn bộ các đường MA (nhưng chỉ cách `MA20 -1.6%`) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | **56,780 / 41,046** | — | Đang test sát hỗ trợ đáy 1 năm |
| `RSI(14)` (SMA) | **43.59** | **22.06** | **Khỏe vượt trội VNINDEX (+21.5 điểm!)** |
| `ATR(14)` | **671 VND (1.62%)** | 23.57 pts (1.51%) | Biến động rất chặt |
| Lợi suất `1W` / `1M` / **`3M`** | **-1.31% / -1.07% / -6.93%** | -3.81% / -5.86% / -12.42% | **Outperform rõ rệt ở cả 1W/1M/3M!** |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | **-9.25% / -6.90% / -6.19%** / +16.89% | -16.07% / -12.75% / -12.14% / +41.44% | **Giữ giá 6M–1Y tốt hơn thị trường chung (`+5.85%` YTD)** |
| Thanh khoản TB 20 phiên | **3.24 tỷ VND/phiên** | — | **Rất mỏng** — dưới chuẩn 10–20 tỷ/phiên |
| Khối ngoại ròng `20D` / `60D` / `1Y` | **-0.39 / -13.64 / -124.43 tỷ** | — | Áp lực bán ròng thu hẹp rõ trong 20 phiên gần nhất (`20/20`, `60/60`, `250/250` phiên đủ dữ liệu) |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 42,664 | **45,549** | 46,441 | 45,287–45,916 (22.83%); 41,510–42,139 (17.21%) | **41,300–41,510 (1.27%)**; 43,398–43,713 (2.58%); 46,336–46,546 (1.49%) | Đệm cầu `HVN` dày tại `41,510–42,139` (17.21%); kháng cự ngắn `45.3–45.9k` |
| **120D** | 43,428 | **45,512** | 46,643 | 44,380–45,810 (43.26%); 46,167–46,405 (6.37%) | **41,046–41,522 (0.89%)**; 43,309–43,666 (2.66%); 46,643–47,000 (1.84%) | **Cụm cung kẹp 6 tháng siêu dày tại `44,380–45,810` (43.3% KL)**; dưới `41,522` là `LVN` mỏng |
| **250D (1Y)** | 45,766 | **51,588** | 52,374 | 49,228–52,374 (39.12%); 45,137–47,654 (27.99%) | **41,046–43,878 (5.45%)**; 53,633–56,780 (3.74%) | Giá dưới hẳn `VAL 250D`; kháng cự lớn 1 năm ở `49.2–52.4k` (39.1% KL) |
| **500D (2Y)** | 43,447 | **49,865** | 54,051 | 44,563–52,376 (61.56%) | **40,099–42,331 (1.96%)**; 59,631–61,306 (2.48%); 61,864–64,096 (2.70%) | Giá `41,500` nằm dưới `VAL 500D` (`43,447`) và trong vùng `LVN` `40.1–42.3k` (chỉ 1.96% KL 2Y) |

**Nhận xét cấu trúc cung–cầu tại `2026-12-28`:** Giá đóng cửa **`41,500`** nằm **dưới `VAL` cả 4 khung (`60D: 42,664`, `120D: 43,428`, `250D: 45,766`, `500D: 43,447`)** và sát ngay biên dưới vùng `HVN` 60D (`41,510–42,139`). Phía dưới **`41,046–41,522` là `LVN` siêu mỏng (0.9–2.0% KL)** — kết hợp thanh khoản giao dịch rất thấp khiến rủi ro trượt giá cao nếu thủng `41,000`. Ngược lại, nếu vượt lại `43,700`, **vùng `44,400–45,800` là tường `HVN` cực dày** (hội tụ `POC 60D/120D` ~`45,512–45,549`).

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (nghìn CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 42,750 | 43,250 | 42,750 | 43,000 | 120.9 | 4.34 | +0.17 |
| `2026-12-16` | 43,000 | 43,500 | 43,000 | 43,050 | 44.7 | 1.93 | +0.45 |
| `2026-12-17` | 43,000 | 43,450 | 43,000 | 43,150 | 28.0 | 1.21 | +0.16 |
| `2026-12-18` | 43,150 | 43,150 | 42,500 | 42,500 | 93.6 | 4.00 | **-1.85** |
| `2026-12-21` | 43,200 | 43,200 | 42,050 | 42,050 | 66.5 | 2.83 | -0.29 |
| `2026-12-22` | 42,000 | 42,300 | 41,450 | 42,000 | **227.5** | 5.81 | **+0.99** |
| `2026-12-23` | 42,000 | 42,250 | 41,800 | 41,950 | 64.1 | 2.69 | +0.10 |
| `2026-12-24` | 42,000 | 42,000 | 41,500 | 41,500 | 112.0 | 4.68 | -0.23 |
| `2026-12-25` | 42,500 | 42,800 | 41,650 | 41,950 | 111.8 | 4.75 | -0.19 |
| `2026-12-28` | 42,250 | 42,500 | 41,500 | 41,500 | 78.5 | 3.29 | -0.20 |

- **Đọc vị VSA (tổng ngoại ròng 10 phiên: `-0.87 tỷ VND`, đủ `10/10` phiên):** Khác với đà bán tháo mạnh của thị trường chung, **SIP chỉ giảm `-1.31%` 1W và giao dịch nén biên độ chặt quanh `41,450–42,800`**. Phiên xả ngoại lớn nhất là **`12-18` (`-1.85 tỷ`, chiếm ~46% GT khớp)** đẩy giá mất `43,000`. Ngay tại vùng đáy `41,450–42,000`, phiên `12-22` xuất hiện nến rút chân kèm `KL` đột biến `227.5k CP` và **khối ngoại hấp thụ `+0.99 tỷ`** (cộng thêm chuỗi `+0.78 tỷ` ở `12-15 → 12-17`). Sau đó 3 phiên cuối `12-24 → 12-28` ngoại bán ròng rất mỏng (`-0.23 / -0.19 / -0.20 tỷ`) và KL co hẹp về `78.5k CP` — cho thấy lực cung suy yếu tại vùng hỗ trợ `41,000–41,500`.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom phòng thủ:** **`41,000 – 42,100`** (đáy 52W `41,046` & `HVN 60D`).
- **Vùng kháng cự ngắn:** **`43,500 – 45,800`** (`MA50`/`MA100`/`POC 60D`/`POC 120D`/`POC 500D`).
- **Mục tiêu trung hạn:** **`48,500 – 52,060`** (`HVN 500D` & `POC 250D`).
- **Ngưỡng cảnh báo kỹ thuật:** Đóng cửa thủng dứt khoát **`41,000`** kèm khối lượng tăng mạnh.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) **Thanh khoản cực mỏng (`3.41 tỷ/phiên`)** — rủi ro trượt giá cao, không phù hợp giải ngân tỷ trọng lớn; (ii) Cần kiểm tra thuyết minh BCTC FY2026 về khoản tiền gửi ngắn hạn tăng vọt lên `13,807.6 tỷ` và chi phí lãi vay Q3/2026 tăng (`88.8 tỷ`); (iii) Lợi ích CĐTS (`MI`) chiếm `9.89%` VCSH; (iv) Quỹ tổ chức nắm giữ rất ít (1 quỹ).
2. **Đề xuất vị thế (`SATELLITE` — Watchlist):** **DUY TRÌ TRONG `WATCHLIST` (`is_active = true`).** Biên an toàn cơ bản cực lớn (**tiền ròng `8,313.4 tỷ` = `82.7%` vốn hóa**, `P/E ex-MI = 7.18x`, `P/B ex-MI = 1.94x`, **cổ tức tiền mặt bùng nổ `12.05%/năm`**, `RSI 43.59` khỏe vượt trội VNINDEX). Phù hợp **theo dõi tích lũy tỷ trọng nhỏ/chia lệnh** quanh vùng hỗ trợ cứng `41,000 – 42,000`.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/E (ex-MI) 7.18x`, `P/B (ex-MI) 1.94x`, Yield **`12.05%`** (giá `41,500`) | **Active (`WATCHLIST / SATELLITE`)** | Nâng cấp toàn diện chuẩn `IDC.md`: FY2021–Q3/2026, `WC/CCC`, `FCF`, cổ tức, 1 quỹ, `RSI/ATR`, VP 60–500D & VSA 10 phiên |
