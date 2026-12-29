# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — POW

> **Mã cổ phiếu:** `POW` — Tổng Công ty Điện lực Dầu khí Việt Nam - CTCP (PetroVietnam Power Corporation)
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Tiện ích / Sản xuất Điện khí, Điện than & Thủy điện)
> **Nhóm danh mục neo-fund:** `SATELLITE` (Watchlist — `public.watchlist.group_type = 'SATELLITE'`, `is_active = true`, `market_tickers.is_watchlist = true`)
> **Lưu ý quy chế:** Thuộc sleeve `SATELLITE` / `WATCHLIST`, **chịu** quy tắc quản trị rủi ro và giới hạn tỷ trọng theo chế độ thị trường (`market_regime_weekly`) của `neo-fund`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q4/2025–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-28` (`market_prices_daily`)
> **Ngày lập báo cáo:** `2026-12-29`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **12,250 VND** | `market_prices_daily` (**sát đáy 52W `11,900`**) |
| Số CP lưu hành (Q3/2026) | **3,067.85 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-28` | **37,581.2 tỷ VND** | `12,250 × 3,067.85M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **58,307.4 / 7,004.3 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isa3`, `isa22`) |
| `P/E` (**ex-MI**) / `P/B` (**ex-MI**) | **5.37x / 0.87x** | EPS TTM **2,283 VND**; BVPS **14,060 VND** (`bsa210 = 3,241.8 tỷ`, 6.99%) |
| `EV/EBITDA` (Q3/2026 Vietcap / tính lại) | **5.51x / 3.61x** | `statistics.evToEbitda`; tính lại = `(Vốn hóa + Net Debt) / EBITDA TTM` |
| `ROE` / `ROA` / `ROIC` (Q3/2026 TTM) | **17.87% / 7.02% / 10.50%** | **Bứt phá ngoạn mục từ đáy FY2024 (`ROE 3.51%`, `ROIC 1.95%`)** |
| Tiền & ĐTNH / Tổng nợ vay (`Net Debt`) | **30,157.7 / 37,525.4 tỷ** (**+7,367.7 tỷ**) | `Net Debt / EBITDA` giảm cực nhanh về **`0.59x`** |
| Thanh khoản TB 20 phiên | **82.59 tỷ VND/phiên** | `market_prices_daily` (thanh khoản rất tốt) |
| Khối ngoại ròng `20D` / **`60D`** / **`1Y`** | **-3.29 / +687.88 / +379.38 tỷ** | **Điểm sáng hiếm hoi: ngoại mua ròng cực mạnh 60D & 1Y** |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **7 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` (**1.61M CP**, ~21.35 tỷ) |

**Luận điểm cốt lõi:**
POW đang trải qua **bước ngoặt cơ bản lớn nhất trong 5 năm** sau khi hoàn tất giai đoạn đầu tư nặng (`CIP` giảm mạnh từ **`19,758.8 tỷ` FY2024 → `909.2 tỷ` FY2025**) và đưa công suất mới vào vận hành thương mại. Trong TTM Q3/2026, **doanh thu thuần vọt lên `58,307.4 tỷ` (`+70.0%` vs FY2025)**, **`EBITDA` tăng gấp `3.16x` FY2024 lên `12,450.9 tỷ`**, **`LNST CĐ mẹ` lập kỷ lục `7,004.3 tỷ` (`+188.6%` vs FY2025)**, kéo **`ROE` từ `3.51%` (FY2024) lên `17.87%`** và **`ROIC` từ `1.95%` lên `10.50%`**. Dù lợi nhuận bùng nổ, thị trường vẫn định giá POW ở mức **rẻ bất thường**: **`P/E ex-MI = 5.37x`** (chiết khấu **`-75.3%`** so với TB 5Y `21.70x`), **`P/B ex-MI = 0.87x`** (dưới sổ sách), **`EV/EBITDA` tính lại chỉ `3.61x`**. Kết hợp với **sức mạnh giá vượt trội VNINDEX (`YTD -3.54% vs -12.75%`, `RSI 38.98 vs 22.06`)** và **khối ngoại gom ròng `+687.88 tỷ` trong 60 phiên**, POW là ứng viên **`SATELLITE / WATCHLIST` ưu tiên rất cao**.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính — Điện lực)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q4/2025–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 24,560.9 | 28,224.1 | 28,329.4 | 30,305.6 | 34,306.1 | 8,901.9 | 12,327.0 | 20,306.3 | 16,772.2 | **58,307.4** |
| Lợi nhuận gộp (`isa5`) | 2,540.0 | 3,726.1 | 2,704.3 | 1,997.7 | 4,478.6 | 1,204.0 | 1,804.3 | 4,585.8 | 2,311.2 | **9,905.3** |
| EBIT (`statistics.ebit`)* | 2,399.6 | 2,858.5 | 1,436.1 | 1,119.9 | 3,231.3 | 3,231.3* | 4,321.1* | 7,499.9* | 8,810.3* | **8,810.3** |
| EBITDA (`statistics.ebitda`)* | 5,217.6 | 5,667.9 | 4,244.9 | 3,938.0 | 6,090.1 | 6,090.1* | 7,437.8* | 10,875.1* | 12,450.9* | **12,450.9** |
| Chi phí lãi vay (`isa8`) | -509.6 | -437.5 | -564.7 | -381.6 | -655.4 | -245.7 | -414.2 | -538.7 | -616.1 | **-1,814.7** |
| LNST hợp nhất (`isa20`) | 2,052.2 | 2,552.9 | 1,282.9 | 1,211.3 | 3,007.1 | 825.2 | 1,300.1 | 3,525.4 | 2,073.1 | **7,723.8** |
| Lợi ích CĐTS (`isa21`) | 253.6 | 492.1 | 244.6 | 99.8 | 580.5 | 255.3 | 100.5 | 150.0 | 213.5 | **719.3** |
| **LNST CĐ mẹ (`isa22`)** | 1,798.6 | 2,060.9 | 1,038.4 | 1,111.6 | 2,426.7 | 569.8 | 1,199.6 | 3,375.3 | 1,859.6 | **7,004.3** |

*\*Ghi chú kiểm chứng: Với các kỳ quý (`Q`), các trường `ebit`, `ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (`RATIO_TTM`)**; các dòng `isa*` là số riêng từng quý.*

**Nhận xét tăng trưởng:**
- **Điểm uốn lợi nhuận lịch sử trong 9T/2026:** Sau giai đoạn 2023–2024 ảm đạm (`LNST CĐ mẹ` ~`1,038–1,112 tỷ/năm`), POW đã bứt phá ngoạn mục: FY2025 tăng **`+118.3% YoY`** lên `2,426.7 tỷ`, và riêng **9T/2026 đạt `6,434.5 tỷ`** — **gấp `2.65x` cả năm FY2025 chỉ sau 3 quý**.
- **Động lực mùa vụ & công suất mới:** Q2/2026 (cao điểm nắng nóng) lập kỷ lục **`20,306.3 tỷ` doanh thu** và **`3,375.3 tỷ` LNST CĐ mẹ**; Q3/2026 dù qua cao điểm vẫn giữ được **`16,772.2 tỷ` doanh thu** và **`1,859.6 tỷ` LNST CĐ mẹ** (cao hơn hẳn nền Q4/2025 `569.8 tỷ`).
- **Lưu ý chi phí lãi vay (`isa8`):** Tăng nhanh theo quy mô nợ dự án mới (`-245.7` → `-414.2` → `-538.7` → **`-616.1 tỷ/quý`**, TTM **`-1,814.7 tỷ`**), nhưng tốc độ tăng của **`EBIT` (`+172.7%` vs FY2025)** hoàn toàn lấn át chi phí lãi vay (`ICR = 4.85x`).

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 10.34% | 13.20% | 9.55% | 6.59% | 13.05% | 13.05% | 14.21% | 17.99% | **16.99%** |
| Biên EBIT (`ebitMargin`) | 9.77% | 10.13% | 5.07% | 3.70% | 9.42% | 9.42% | 11.23% | 15.18% | **15.11%** |
| Biên ròng (`afterTaxProfitMargin`) | 8.36% | 9.05% | 4.53% | 4.00% | 8.77% | 8.77% | 9.97% | 13.36% | **13.25%** |
| **`ROE`** | 5.77% | 6.97% | 3.35% | 3.51% | 7.33% | 7.33% | 9.15% | 16.16% | **17.87%** |
| **`ROA`** | 3.36% | 3.75% | 1.63% | 1.48% | 2.88% | 2.88% | 3.58% | 6.33% | **7.02%** |
| **`ROIC`** | 6.06% | 6.76% | 3.07% | 1.95% | 4.89% | 4.89% | 5.78% | 9.09% | **10.50%** |
| `DSO` (ngày thu tiền) | 97.5 | 97.7 | 144.8 | 143.5 | 134.7 | 134.7 | 129.1 | 122.8 | **126.2** |
| `DIO` (ngày tồn kho) | 29.6 | 29.2 | 30.3 | 25.5 | 24.3 | 24.3 | 26.4 | 21.9 | **19.0** |
| `DPO` (ngày trả tiền) | 98.5 | 108.7 | 165.9 | 204.2 | 187.3 | 187.3 | 157.8 | 124.8 | **108.8** |
| **Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`)** | 28.6 | 18.3 | 9.2 | -35.1 | -28.3 | -28.3 | -2.3 | 19.9 | **36.3** |

**Nhận xét:**
- **Tái định hình toàn bộ biên lợi nhuận:** Biên LNG tăng gấp **`2.58x`** so với đáy FY2024 (`6.59% → 16.99%`), biên EBIT vọt lên **`15.11%`** (gấp `4.08x` FY2024 `3.70%`), kéo **`ROE` vượt `17.8%`** và **`ROIC` vượt `10.5%`** — mức cao nhất trong toàn bộ lịch sử niêm yết của POW.
- **Vốn lưu động đặc thù ngành điện:** `DSO` cao (`126.2 ngày`, giảm dần từ đỉnh `144.8 ngày` FY2023) do độ trễ thanh toán từ EVN; `DPO` thu hẹp từ `204.2 ngày` (FY2024) về `108.8 ngày` (Q3/2026) khiến `CCC` chuyển dương nhẹ `+36.3 ngày`.

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 52,976.9 | 56,843.2 | 70,362.1 | 79,915.0 | 88,611.9 | **108,973.6** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 31,125.4 | 33,281.5 | 34,119.4 | 34,680.6 | 37,215.9 | **46,376.2** |
| Lợi ích CĐTS (`bsa210`) | 2,487.5 | 2,765.0 | 2,704.6 | 2,671.4 | 3,000.8 | **3,241.8** |
| **VCSH CĐ mẹ (`bsa78 - bsa210`)** | 28,637.9 | 30,516.5 | 31,414.8 | 32,009.2 | 34,215.1 | **43,134.4** |
| Tiền + ĐT ngắn hạn (`bsa2+bsa5`) | 8,754.9 | 9,901.5 | 10,830.6 | 15,676.2 | 19,268.8 | **30,157.7** |
| Tổng nợ vay (`bsa56+bsa71`) | 8,457.8 | 9,017.0 | 12,678.9 | 22,659.4 | 28,887.1 | **37,525.4** |
| **Nợ vay ròng (`Net Debt`)** | -297.1 | -884.5 | 1,848.3 | 6,983.2 | 9,618.3 | **+7,367.7** |
| `Net Debt / EBITDA` | -0.06x | -0.16x | 0.44x | 1.77x | 1.58x | **0.59x** |
| **XDCB dở dang (`CIP`, `bsa188`)** | 405.4 | 935.6 | 9,032.0 | **19,758.8** | 909.2 | **1,659.6** |
| `D/E` (tổng nợ phải trả/VCSH) | 0.70x | 0.71x | 1.06x | 1.30x | 1.38x | **1.35x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 0.27x | 0.27x | 0.37x | 0.65x | 0.78x | **0.81x** |
| Thanh toán hiện hành / nhanh | 1.10 / 0.83 | 1.36 / 1.13 | 1.08 / 0.86 | 0.90 / 0.70 | 1.17 / 0.67 | **1.38 / 1.32** |
| `CFO` (`cfa18`) | 5,146.7 | 3,156.4 | 3,352.1 | 4,343.8 | 2,094.2 | **+1,419.1 (TTM)** |
| `Capex` (`cfa19`) | -285.7 | -2,601.4 | -6,312.4 | -9,792.9 | -5,180.0 | **-3,501.9 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | 4,861.0 | 555.0 | -2,960.3 | -5,449.1 | -3,085.8 | **-2,082.8 (TTM)** |
| **Khả năng trả lãi (`ICR = EBIT / |Lãi vay|`)** | 4.71x | 6.53x | 2.54x | 2.93x | 4.93x | **4.85x** |

**Điểm nhấn quan trọng:**
1. **Đã chính thức vượt qua đỉnh chu kỳ Capex:** `Capex` thu hẹp mạnh từ **`-9,792.9 tỷ` (FY2024)** về **`-5,180.0 tỷ` (FY2025)** và **`-236.7 tỷ` riêng quý Q3/2026**; `CIP` giảm từ `19,758.8 tỷ` về **`1,659.6 tỷ`**.
2. **Dòng tiền `CFO` bùng nổ trở lại ở Q3/2026:** Riêng Q3/2026, **`CFO` đạt `+5,682.5 tỷ`** và **`FCF` đạt `+5,445.8 tỷ`**, kéo `Net Debt` giảm mạnh `-4,279.3 tỷ` chỉ trong 1 quý (từ `11,647.0` Q2 xuống **`7,367.7 tỷ` Q3**) — đưa **`Net Debt / EBITDA` xuống mức siêu an toàn `0.59x`**!
3. **Lượng tiền mặt khổng lồ (`30,157.7 tỷ VND`):** Tương đương **`80.2%` vốn hóa thị trường**, nâng `Current Ratio` lên **`1.38x`** và `Quick Ratio` lên **`1.32x`**.

### 2.4. Định giá (`ex-MI`), Chính sách Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích CĐTS):**
  - `EPS_TTM (ex-MI) = 7,004.3 tỷ / 3,067.85M = 2,283 VND` → **`P/E (ex-MI) = 12,250 / 2,283 = 5.37x`**.
  - `BVPS (ex-MI) = (46,376.2 - 3,241.8) / 3,067.85M = 14,060 VND` → **`P/B (ex-MI) = 12,250 / 14,060 = 0.87x`** (`MI` chiếm **`6.99%`** VCSH).
  - `EV/EBITDA` tính lại: `(37,581.2 + 7,367.7) / 12,450.9 =` **`3.61x`** *(Vietcap Q3/2026: `5.51x`)*.
- **Lịch sử định giá 5 năm (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (`2026-12-28`, ex-MI) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 15.08x | 13.48x | 32.36x | 31.49x | 16.09x | **21.70x** | **5.37x** *(chiết khấu `-75.3%`)* |
| `P/B` | 0.87x | 0.86x | 0.89x | 0.93x | 1.02x | **0.91x** | **0.87x** *(dưới sổ sách)* |
| `EV/EBITDA` | 4.83x | 4.78x | 7.62x | 10.37x | 9.38x | **7.40x** | **5.51x** *(Vietcap)* |

- **Chính sách cổ tức & tăng vốn (`corporate_events`, 2021–2026):**
  - `2025-12-10`: **Quyền mua CP tỷ lệ `12.0%`** (nâng số CP từ `2,341.9M` lên **`3,067.9M`**, củng cố vốn sau dự án lớn).
  - `2021-09-30`: Cổ tức tiền mặt `200 VND/CP` (năm 2020). Do dồn lực cho Capex, POW chưa chia cổ tức tiền mặt trong 2022–2025 — **kỳ vọng tái khởi động cổ tức tiền mặt khi `FCF` dương mạnh trở lại từ 2027**.
- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **7 quỹ** nắm giữ **`1,605,310 CP`** (~**`21.35 tỷ VND`**), tỷ trọng TB **`3.64%`** (max **`7.95%`** tại `TCGF`):

| Quỹ tổ chức (`fund_code`) | Số CP nắm giữ | Giá trị (tỷ VND) | Tỷ trọng danh mục |
| :--- | ---: | ---: | :---: |
| `TCGF` | 300,000 | 3.99 | **7.95%** |
| `TCRES` | 503,300 | 6.69 | 5.08% |
| `VCAMDF` | 110,000 | 1.46 | 4.71% |
| `TCSME` | 345,500 | 4.60 | 4.57% |
| `VCAMBF` | 275,000 | 3.66 | 2.49% |
| `AEIF` | 71,500 | 0.95 | 0.71% |

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `POW` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **12,250** | 1,556.94 | Cách đáy 52W chỉ **`+2.9%`**, cách đỉnh 52W `-27.3%` |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | **12,755 / 12,750 / 12,840 / 13,237** | 1,639 / 1,687 / 1,732 / 1,765 | Các MA **hội tụ rất chặt quanh `12,750–13,240`** |
| Đỉnh / Đáy 52 tuần (đã ĐC) | **16,850 / 11,900** | 1,933 / 1,554 | Nền giá chặt hơn thị trường |
| `RSI(14)` (SMA) | **38.98** | **22.06** | **Khỏe vượt trội VNINDEX (+16.9 điểm!)** |
| `ATR(14)` | **357 VND (2.91%)** | 24 pts (1.51%) | Biến động trung bình |
| Lợi suất `1W` / `1M` / **`3M`** | **-2.39%** / -7.20% / **-3.54%** | -3.81% / -5.86% / -12.42% | **Outperform mạnh ở 1W (`+1.4%`) và 3M (`+8.9%`)!** |
| Lợi suất `6M` / **`YTD`** / **`1Y`** / `3Y` | -17.23% / **-3.54%** / **-4.30%** / +31.16% | -16.07% / -12.75% / -12.14% / +41.44% | **Giữ giá YTD (`+9.2%`) & 1Y (`+7.8%`) tốt hơn VNINDEX** |
| `ADTV 20D` / Ngoại `20D` / **`60D`** / **`1Y`** | **54.20 tỷ** / **+0.57** / **`+691.74`** / **`+383.24 tỷ`** | — | **Khối ngoại gom ròng rất mạnh ở 60D & 1Y (`20/20`, `60/60`, `250/250` phiên đủ dữ liệu)** |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 12,251 | **12,582** | 13,148 | 12,446–12,797 (34.75%); 12,836–13,031 (16.26%) | **11,900–12,212 (4.76%)**; 13,577–13,850 (2.66%) | Giá `12,250` sát đúng **`VAL` 60D (`12,251`)**; trên đầu là 51.0% KL tập trung tại `12,446–13,031` |
| **120D** | 12,431 | **12,578** | 13,611 | 12,490–13,021 (34.58%); 13,198–13,552 (23.26%); 13,670–13,729 (2.88%) | **11,900–12,254 (3.19%)**; 14,024–14,850 (4.71%) | Giá dưới nhẹ `VAL` 120D; kháng cự lõi `12,490–13,552` (~57.8% KL); `LVN` trên `14,024` rất thông thoáng nếu bứt phá |
| **250D (1Y)** | 12,593 | **13,236** | 14,375 | 12,494–14,375 (75.33%) | **11,900–12,296 (1.51%)**; 14,969–16,850 (7.64%) | 75.3% KL cả năm nén chặt trong `12,494–14,375` (`POC` trùng `MA200` `13,237`); dưới `12,296` là `LVN` mỏng |
| **500D (2Y)** | 11,659 | **12,611** | 14,774 | 12,178–14,428 (60.13%); 10,621–10,794 (3.36%) | 14,947–16,850 (4.42%); 8,199–9,756 (2.87%); 10,275–10,448 (0.64%) | Giá `12,250` nằm **trong Value Area 2 năm** (`11,659–14,774`) và ngay biên dưới cụm `HVN` lớn `12,178–14,428` |

**Nhận xét cấu trúc cung–cầu tại `2026-12-28`:** Giá đóng cửa **`12,250`** đứng **sát `VAL 60D` (`12,251`)**, dưới nhẹ `VAL 120D/250D` (`12,431/12,593`) nhưng vẫn **nằm vững trong biên `VAL–VAH` 500D (`11,659–14,774`)**. Vùng **`11,900–12,296` là `LVN` mỏng (1.5–4.8% KL)** nên nếu thủng đáy 52W `11,900` giá dễ trượt nhanh về vùng `HVN` sâu `10,621–10,794`. Ngược lại, **kháng cự dày đặc `12,450–13,550`** hội tụ `POC` cả 4 khung (`12,578–13,236`) và 4 đường MA; một khi bứt qua `14,000–14,400`, vùng **`LVN` `14,947–16,850` rất thoáng** để hướng lên đỉnh cũ.

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 12,700 | 12,800 | 12,650 | 12,750 | 3.14 | 23.50 | -3.79 |
| `2026-12-16` | 12,700 | 13,200 | 12,700 | 13,050 | 13.95 | 91.88 | +0.68 |
| `2026-12-17` | 13,100 | 13,200 | 12,850 | 12,850 | 10.08 | 73.06 | +2.60 |
| `2026-12-18` | 12,950 | 13,000 | 12,850 | 12,950 | 13.85 | 43.67 | +2.74 |
| `2026-12-21` | 12,950 | 13,000 | 12,550 | 12,550 | 8.52 | 61.23 | +2.49 |
| `2026-12-22` | 12,600 | 12,900 | 12,450 | 12,700 | 9.94 | 48.47 | -1.50 |
| `2026-12-23` | 12,750 | 12,800 | 12,550 | 12,550 | 5.51 | 22.63 | -3.01 |
| `2026-12-24` | 12,550 | 12,650 | 12,000 | 12,000 | 8.00 | 78.25 | -3.88 |
| `2026-12-25` | 12,000 | 12,500 | 12,000 | **12,400** | **11.04** | 72.26 | **+20.41** |
| `2026-12-28` | 12,450 | 12,650 | 12,250 | 12,250 | 5.17 | 60.75 | **+13.19** |

- **Đọc vị VSA & Cấu trúc cung–cầu (tổng ngoại ròng 10 phiên: `+29.91 tỷ VND`, đủ `10/10` phiên):**
  1. **Nền giá phòng thủ cực khỏe so với thị trường chung:** Trong khi `VNINDEX` rơi xuyên thủng đáy, POW chỉ dao động biên độ hẹp **`12,000 – 13,200`** và được **khối ngoại mua ròng 6/10 phiên (`+29.91 tỷ`)**.
  2. **Chuỗi gom chủ động của khối ngoại khi test vùng đáy:** Giai đoạn `12-16 → 12-21` ngoại mua ròng 4 phiên liên tiếp (`+8.51 tỷ`). Sau 3 phiên bán nhẹ (`12-22 → 12-24`, tổng `-8.39 tỷ`) đưa giá về `12,000`, xuất hiện tín hiệu **`Stopping Volume` / hấp thụ cung rõ nét**: phiên `12-25` bật tăng **`+3.33%`** đóng cửa `12,400` kèm `KL 11.04M CP` và **ngoại gom đột biến `+20.41 tỷ`**. Phiên `12-28` kiểm định lại `12,250` với **`KL` co hẹp hơn một nửa (`5.17M CP`, Test No Supply)** và ngoại tiếp tục mua ròng mạnh **`+13.19 tỷ`** (**`+33.60 tỷ` chỉ trong 2 phiên cuối**).

### 3.4. Bản đồ Vùng giá Chiến lược
- **Vùng hỗ trợ / Gom (Accumulation):** **`11,900 – 12,500`** (đáy 52W `11,900`, mốc tròn `12,000` nơi ngoại gom mạnh).
- **Vùng kháng cự ngắn / Điểm kích hoạt Breakout:** **`12,750 – 13,400`** (hội tụ **`MA20`/`MA50`/`MA100`/`MA200`** và **`POC 60D/120D/250D/500D`**). Vượt **`13,400`** kèm `KL > 10–12M CP` mở ra xu hướng tăng trung hạn mới!
- **Mục tiêu trung hạn (Target):** **`15,500 – 16,850`** (vùng đỉnh 52W).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`11,900`** kèm `KL > 10M CP`.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`
1. **Rủi ro trọng yếu:**
   - **Độ trễ thanh toán từ EVN (`DSO = 126.2 ngày`):** Có thể gây biến động `CFO` từng quý (như Q2/2026 `CFO` âm `-4,017 tỷ` trước khi hồi mạnh `+5,682.5 tỷ` ở Q3).
   - **Chi phí lãi vay tăng cao (`-1,814.7 tỷ TTM`):** Do nợ vay tài trợ dự án đạt `37,525.4 tỷ` (nhạy cảm nếu lãi suất tăng hoặc USD/VND biến động mạnh).
   - **Chưa có cổ tức tiền mặt giai đoạn 2022–2025** (dồn lực cho Capex).
   - **Kháng cự hội tụ dày đặc ở `12,750 – 13,400`** (chứa `~40%` khối lượng 2 năm).
2. **Đề xuất vị thế (`SATELLITE` — Watchlist):**
   - **XẾP HẠNG ƯU TIÊN CAO TRONG NHÓM `SATELLITE / WATCHLIST` (ngang hàng hoặc vượt `IDC`/`BMP` về động lực tăng trưởng).** Cơ bản lột xác rõ rệt (`LNST TTM +189%`, `ROE 17.9%`, `P/E 5.37x`, `P/B 0.87x`), **`Net Debt / EBITDA = 0.59x`**, dòng tiền `Q3` bùng nổ `+5,446 tỷ FCF`, **khối ngoại mua ròng `+688 tỷ / 60D`**, và **VSA tạo đáy `12,000` rất đẹp**.
   - **Điều kiện giải ngân:** Có thể **thăm dò từng phần quanh `12,000 – 12,500`** hoặc **gia tăng khi bứt phá dứt khoát qua `13,400`** kèm `KL > 10M CP` khi chế độ thị trường (`market_regime_weekly`) ủng hộ.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/E (ex-MI) 5.37x`, `P/B (ex-MI) 0.87x`, `EV/EBITDA 3.61x` (giá `12,250`) | **Active (`WATCHLIST / SATELLITE`)** | Đạt chuẩn `06_thesis_report_guide.md` & mẫu `REE.md` (FY2021–Q3/2026, `WC/CCC`, `CIP`, `FCF`, cổ tức, 7 quỹ, VP 60–500D, VSA 10P) |
