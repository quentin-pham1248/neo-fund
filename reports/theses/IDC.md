# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — IDC

> **Mã cổ phiếu:** `IDC` — Tổng Công ty IDICO - CTCP
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Bất động sản Khu công nghiệp & Hạ tầng)
> **Nhóm danh mục neo-fund:** `SATELLITE` (Watchlist — `market_tickers.is_watchlist = true`, bảng `watchlist` `is_active = true`)
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-23` (`market_prices_daily`, 1.488 phiên; *bản ghi `2026-12-24` trên Supabase có `volume = 0`, chưa có giao dịch thực tế*)
> **Ngày lập báo cáo:** `2026-12-24`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-23`) | **34,000 VND** | `market_prices_daily` (`adj_close = 34,000`) |
| Số CP lưu hành (Q3/2026) | **417.45 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-23` | **14,193.3 tỷ VND** | `34,000 × 417.45M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **7,991.7 / 1,822.3 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`financial_fundamentals`) |
| `P/E` (ước tính tại 34,000, **ex-MI**) / `P/B` (**ex-MI**) | **7.79x / 1.96x** | EPS TTM (loại trừ CĐTS `isa21`): **~4,365 VND**; BVPS Q3/2026 (loại trừ CĐTS `bsa210`): **~17,380 VND** |
| `EV/EBITDA` (Q3/2026 Vietcap / ước tính) | **7.56x / 4.49x** | `statistics.evToEbitda` (Q3/2026); tính lại = `(Vốn hóa + Net Debt) / EBITDA TTM` |
| Thanh khoản TB 10 phiên gần nhất | **~44.6 tỷ VND/phiên** | `market_prices_daily` (ước tính từ `close × volume`, đạt chuẩn ≥ 10–20 tỷ) |
| Tín hiệu định lượng (`2026-12-23`) | **`NEUTRAL` (Điểm: `41.0`)** | `agent_signals` (`RSI14 = 39.62`, `volume_ratio = 0.47x`) |

**Luận điểm cốt lõi:**
IDC là doanh nghiệp BĐS KCN đầu ngành với **bảng cân đối ở trạng thái tiền ròng** (`Tiền + ĐTNH = 7,044.3 tỷ` vs `Tổng nợ vay = 5,497.1 tỷ`, **`Net Debt = -1,547.2 tỷ VND`**) và hiệu quả sinh lời vượt trội (`ROE` TTM **26.80%**, `ROIC` **15.06%**). Định giá hiện tại rất hấp dẫn so với lịch sử (`P/E ex-MI ~ 7.79x`, `P/B ex-MI ~ 1.96x`, `EV/EBITDA` Vietcap **7.56x**). Tuy nhiên, **rủi ro ngắn hạn** nằm ở việc **dòng tiền hoạt động (`CFO`) TTM suy giảm mạnh** về **1,181.8 tỷ** (từ 3,913.9 tỷ FY2025), biên gộp Q3/2026 thu hẹp còn **32.74%**, và `DIO` tăng vọt lên **314.9 ngày** khi `CIP` (`bsa188`) giảm mạnh từ **6,872.3 tỷ (Q1/2026)** về **638.5 tỷ (Q3/2026)**. Cổ phiếu đang chiết khấu **-24.78%** từ đỉnh 52 tuần, giao dịch ngay tâm `POC` 60–250 phiên quanh **33,600–34,000 VND** — phù hợp **giữ trong Watchlist theo dõi tích lũy**.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 4,301.2 | 7,485.4 | 7,237.0 | 8,846.4 | 8,588.1 | 2,160.1 | 1,485.5 | 2,270.5 | 2,075.6 | **7,991.7** |
| Lợi nhuận gộp (`isa5`) | 737.4 | 3,059.8 | 2,423.1 | 3,337.3 | 3,060.0 | 707.0 | 388.7 | 849.0 | 671.8 | **2,616.5** |
| EBIT (`statistics.ebit`) | 477.2 | 2,726.0 | 2,060.8 | 2,939.5 | 2,663.9 | 2,663.9* | 2,531.1* | 2,831.7* | 2,237.9* | **2,237.9** |
| EBITDA (`statistics.ebitda`) | 865.7 | 3,764.4 | 2,917.4 | 4,292.1 | 3,650.1 | 3,650.1* | 3,439.9* | 3,680.1* | 2,816.7* | **2,816.7** |
| Chi phí lãi vay (`isa8`) | -173.2 | -178.6 | -184.9 | -130.3 | -142.5 | -43.9 | -58.7 | -56.4 | -56.4 | **-215.4** |
| LNST hợp nhất (`isa20`) | 578.0 | 2,054.7 | 1,656.0 | 2,392.4 | 2,354.1 | 540.0 | 337.9 | 663.3 | 540.4 | **2,081.6** |
| Lợi ích CĐTS (`isa21`) | 123.7 | 287.2 | 262.4 | 396.3 | 422.3 | 90.9 | 67.3 | 53.5 | 47.5 | **259.3** |
| LNST CĐ mẹ (`isa22`) | 454.3 | 1,767.5 | 1,393.6 | 1,996.1 | 1,931.8 | 449.1 | 270.6 | 609.8 | 492.8 | **1,822.3** |

*\*Ghi chú kiểm chứng: Với các kỳ quý (`Q`), các trường `ebit`, `ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (RATIO_TTM)**; các dòng `isa*` là số riêng của từng quý.*

**Nhận xét tăng trưởng:**
- **Mở rộng quy mô mạnh giai đoạn 2021–2024, chững lại nhẹ trong 2025–2026:** Doanh thu FY2024 đạt đỉnh **8,846.4 tỷ** (gấp 2.06 lần FY2021), FY2025 giảm nhẹ **-2.9% YoY** (8,588.1 tỷ), TTM Q3/2026 đạt **7,991.7 tỷ** (-7.0% so với FY2025).
- **Lợi nhuận 9T/2026 giảm nhẹ so với cùng kỳ:**
  - Doanh thu 9T/2026 đạt **5,831.6 tỷ** vs 9T/2025 **6,428.0 tỷ (-9.3% YoY)**.
  - LNST CĐ mẹ 9T/2026 đạt **1,373.2 tỷ** vs 9T/2025 **1,482.7 tỷ (-7.4% YoY)**.
  - Điểm tích cực là **chi phí lãi vay (`isa8`) TTM chỉ -215.4 tỷ** (tăng do quy mô nợ vay mở rộng trong năm 2025 nhưng vẫn rất nhỏ so với EBIT 2,237.9 tỷ).
- **Lợi ích CĐTS (`isa21`) giảm rõ rệt:** từ 422.3 tỷ (FY2025, 17.9% LNST hợp nhất) xuống **259.3 tỷ TTM** (12.5% LNST hợp nhất), giúp tỷ trọng lợi nhuận thuộc về cổ đông công ty mẹ cải thiện.

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 17.14% | 40.88% | 33.48% | 37.72% | 35.63% | 34.99% | 36.44% | **32.74%** |
| Biên EBIT (`ebitMargin`) | 11.09% | 36.42% | 28.48% | 33.23% | 31.02% | 30.57% | 32.22% | **28.00%** |
| Biên ròng (`afterTaxProfitMargin`) | 13.44% | 27.45% | 22.88% | 27.04% | 27.41% | 27.48% | 28.70% | **26.05%** |
| `ROE` | 9.10% | 39.96% | 28.10% | 37.70% | 32.00% | 29.15% | 32.74% | **26.80%** |
| `ROA` | 2.97% | 10.68% | 8.02% | 10.93% | 9.20% | 8.49% | 9.48% | **7.76%** |
| `ROIC` | 5.57% | 28.41% | 21.19% | 28.42% | 18.84% | 17.34% | 20.03% | **15.06%** |
| `DSO` (ngày thu tiền) | 38.5 | 25.7 | 36.5 | 33.4 | 33.1 | 35.0 | 33.0 | **35.3** |
| `DIO` (ngày tồn kho) | 55.8 | 67.8 | 90.8 | 89.5 | 89.3 | 89.6 | 191.1 | **314.9** |
| `DPO` (ngày trả tiền) | 30.9 | 26.5 | 24.9 | 20.4 | 20.7 | 21.9 | 20.2 | **21.0** |
| Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`)* | 63.4 | 67.0 | 102.4 | 102.5 | 101.7 | 102.7 | 203.9 | **329.2** |

*\*Ghi chú kiểm chứng: Tính chuẩn theo `CCC = DSO + DIO - DPO` từ số `daySaleOutstanding`, `daysInventoryOutstanding`, `daysPayableOutstanding` trong `raw_json->'statistics'` trên Supabase.*

**Nhận xét:**
- **Biên lợi nhuận duy trì ở vùng cao của ngành BĐS KCN** (biên gộp 32.7–36.4%, biên EBIT 28.0%, biên ròng 26.1%), dù có xu hướng thu hẹp nhẹ ~2.9 điểm % so với FY2025.
- **`ROE` đạt 26.80%** và **`ROIC` 15.06%** — vẫn thuộc nhóm dẫn đầu thị trường, song thấp hơn đỉnh FY2024 (`ROE 37.70%`, `ROIC 28.42%`) do nền vốn chủ sở hữu mở rộng.
- **Biến động đột biến ở `DIO` (89.6 → 191.1 → 314.9 ngày):** diễn ra đồng thời với việc `CIP` (`bsa188`) giảm mạnh từ 6,872.3 tỷ (Q1/2026) xuống 604.2 tỷ (Q2/2026), nhiều khả năng do **kết chuyển dự án dở dang sang hàng tồn kho / thành phẩm đất KCN chờ bàn giao** — cần xác minh thêm trong thuyết minh BCTC Q3/2026.

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 16,075.8 | 17,013.4 | 17,720.4 | 18,800.2 | 23,201.5 | **23,631.7** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 5,028.0 | 6,127.9 | 6,204.9 | 7,207.6 | 8,263.0 | **9,358.5** |
| Lợi ích CĐ không kiểm soát (`bsa210`) | 1,128.4 | 1,181.9 | 1,232.2 | 1,591.8 | 1,803.7 | **2,103.2** |
| **VCSH cổ đông công ty mẹ (`bsa78 - bsa210`)** | 3,899.6 | 4,946.0 | 4,972.7 | 5,615.8 | 6,459.3 | **7,255.3** |
| Tiền + Đầu tư ngắn hạn (`bsa2+bsa5`) | 2,663.7 | 2,129.6 | 2,243.3 | 4,452.5 | 7,360.1 | **7,044.3** |
| Tổng nợ vay (`bsa56+bsa71`) | 3,532.3 | 3,467.7 | 3,522.5 | 3,136.0 | 5,877.1 | **5,497.1** |
| **Nợ vay ròng (Net Debt; âm = tiền ròng)** | 868.6 | 1,338.1 | 1,279.2 | -1,316.5 | -1,483.0 | **-1,547.2** |
| `Net Debt / EBITDA` | 1.00x | 0.36x | 0.44x | -0.31x | -0.41x | **-0.55x** |
| XDCB dở dang (`CIP`, `bsa188`) | 4,607.5 | 1,769.7 | 5,099.4 | 4,619.4 | 6,751.8 | **638.5** |
| `D/E` (tổng nợ phải trả/VCSH) | 2.20x | 1.78x | 1.86x | 1.61x | 1.81x | **1.53x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 0.70x | 0.57x | 0.57x | 0.44x | 0.71x | **0.59x** |
| Thanh toán hiện hành / nhanh | 1.65 / 0.56 | 1.80 / 0.85 | 1.51 / 0.94 | 1.64 / 0.82 | 1.75 / 0.30† | **3.22 / 1.64** |
| `CFO` (`cfa18`) | 774.2 | 2,065.4 | 2,796.2 | 4,085.2 | 3,913.9 | **1,181.8 (TTM)** |
| `Capex` (`cfa19`) | -1,066.2 | -1,496.7 | -1,171.0 | -793.7 | -3,103.5 | **-1,657.5 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | -292.0 | 568.7 | 1,625.2 | 3,291.5 | 810.4 | **-475.7 (TTM)** |
| Chi phí lãi vay (`isa8`) | -173.2 | -178.6 | -184.9 | -130.3 | -142.5 | **-215.4 (TTM)** |
| **Khả năng trả lãi (`ICR = EBIT / |Lãi vay|`)** | 2.76x | 15.26x | 11.15x | 22.56x | 18.69x | **10.39x** |

*†Hệ số thanh toán nhanh FY2025 (`0.30`) khác định nghĩa quý (Q4/2025: `1.52`, Q3/2026: `1.64`). `CFO`/`Capex` TTM là tổng Q4/2025 → Q3/2026.*

**Điểm nhấn quan trọng:**
1. **Bảng cân đối rất an toàn (tiền ròng dương):** Lượng tiền & ĐTNH đạt **7,044.3 tỷ VND** (~49.6% vốn hóa!), cao hơn tổng nợ vay **1,547.2 tỷ VND** (`Net Debt / EBITDA = -0.55x`, `ICR = 10.39x`).
2. **`CFO` TTM suy giảm mạnh là điểm cần giám sát:** `CFO / LNST CĐ mẹ` TTM chỉ đạt **0.65x** (giảm sâu từ 2.05x FY2024 và 2.03x FY2025), khiến `FCF` TTM chuyển âm **-475.7 tỷ VND**. Cần kiểm tra tiến độ thu tiền khách hàng / người mua trả tiền trước trong Q4/2026.
3. **Chu kỳ đầu tư (`Capex`) có dấu hiệu hoàn tất một pha lớn:** Sau năm FY2025 giải ngân Capex kỷ lục **-3,103.5 tỷ**, `CIP` giảm mạnh từ 6,872.3 tỷ (Q1/2026) xuống **638.5 tỷ (Q3/2026)**.

### 2.4. Định giá (Loại trừ Lợi ích CĐ thiểu số — ex-MI) & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = 1,822.3B / 417.45M` = **4,365 VND** → `P/E (ex-MI) = 34,000 / 4,365 =` **7.79x** *(loại trừ `isa21` = 259.3 tỷ TTM)*.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares = (9,358.5 - 2,103.2) / 417.45M` = **17,380 VND** → `P/B (ex-MI) = 34,000 / 17,380 =` **1.96x** *(loại trừ `bsa210` = **2,103.2 tỷ** Q3/2026, chiếm **22.47%** tổng VCSH)*.
- **So sánh lịch sử định giá (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (Q3/2026 Vietcap) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 21.16x | 9.82x | 13.27x | 6.02x | 6.66x | 11.39x | **7.77x** |
| `P/B` | 2.44x | 3.48x | 3.70x | 2.14x | 1.99x | 2.75x | **1.95x** |
| `EV/EBITDA` | 14.49x | 5.20x | 7.05x | 3.02x | 4.98x | 6.95x | **7.56x** |

  - Tại giá `34,000` (`2026-12-23`): `P/E (ex-MI)` **7.79x** (chiết khấu **-31.6%** so với TB 5 năm 11.39x); `P/B (ex-MI)` **1.96x** (thấp hơn TB 5 năm 2.75x); `EV/EBITDA` tính lại bỏ tiền ròng: `(14,193.3 - 1,547.2) / 2,816.7 =` **4.49x** (tham chiếu thận trọng Vietcap Q3/2026: **7.56x**).
- **Biến động số lượng cổ phiếu lưu hành:** Số CP tăng từ `330.00M` (FY2024) → `379.50M` (FY2025, +15%) → **`417.45M` (Q2/2026, +10%)**, phản ánh các đợt chia cổ tức cổ phiếu đều đặn giúp tăng thanh khoản. *(Bảng `corporate_events` hiện chưa truy vấn theo cột `ex_right_date`.)*

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-23`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `IDC` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-23`) | **34,000** | 1,605.59 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 35,315 / 35,036 / 34,010 / 35,910 | 1,651 / 1,696 / 1,738 / 1,767 | IDC **bám sát `MA100` (34,010)**, còn dưới `MA20` (-3.7%), `MA50` (-3.0%) & `MA200` (-5.3%) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 45,201 / 30,000 | 1,928 / 1,591 | Drawdown **-24.78%** từ đỉnh 52W, cách đáy 52W **+13.33%** |
| `RSI(14)` (SMA) | **43.10** | 32.70 | Khỏe hơn VNINDEX (+10.4 điểm), trung tính yếu |
| `ATR(14)` *(đến `2026-12-23`)* | **1,136 VND (3.34%)** | 23.57 pts (1.51%) | Biến động gấp ~2.2x thị trường chung |
| Lợi suất `1W` / `1M` / `3M` | **-4.49% / -2.30% / +1.19%** | -3.14% / -5.39% / -9.55% | **Vượt trội mạnh trong 3M (+10.74% vs VNINDEX)** và 1M (+3.09%) |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | **-4.50% / +7.04% / +7.04% / +2.30%** | -14.51% / -10.03% / -4.26% / +45.66% | **Outperform rõ rệt YTD (+17.07%) & 1Y (+11.30%)** so với thị trường chung |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` *(đến `2026-12-23`)* | **+108.66 / +251.09 / +872.35 tỷ** | — | **Điểm sáng hiếm hoi: ngoại mua ròng bền bỉ cả 20D, 60D lẫn 1Y** |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-23`)

*Dữ liệu đã sử dụng chuỗi giá điều chỉnh (`adj_close` / OHLC adjusted) từ `market_prices_daily` trên Supabase.*

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | **33,044** | **33,928** | **35,332** | 34,708–35,644 (33.09%); 33,148–33,980 (32.85%) | 31,900–33,044 (1.53%); 36,268–37,100 (4.28%) | Giá `34,000` nằm **ngay tâm `POC 60D` (`33,928`)**; hỗ trợ `HVN` sát dưới `33.1–34.0k`, kháng cự `34.7–35.6k` |
| **120D** | **32,780** | **33,180** | **35,820** | 32,940–34,220 (37.31%); 34,700–35,660 (21.28%) | 29,100–31,020 (5.13%); 36,300–37,100 (2.12%); 31,180–31,660 (2.09%) | Giá trong `VA 120D`, phía trên `POC` (`33,180`); `32.9–34.2k` đỡ tốt (37.3% KL) |
| **250D** | **31,504** | **33,366** | **40,307** | 31,843–35,906 (39.44%); 37,599–38,614 (8.44%); 41,661–42,677 (8.39%) | 28,796–31,166 (2.69%); 43,693–45,724 (3.18%) | Nền cân bằng lớn `31.8–35.9k` (39.4% KL); kháng cự trung hạn tại `37.6–38.6k` |
| **500D** | **30,900** | **33,911** | **40,165** | 31,363–35,996 (44.99%); 37,385–38,312 (6.67%); 39,702–40,165 (2.99%) | 22,561–29,047 (6.61%); 42,945–45,724 (2.87%) | **`POC 60D` (`33,928`) & `POC 500D` (`33,911`) trùng khít** — vùng hỗ trợ cấu trúc cực vững |

**Nhận xét Volume Profile:** IDC có cấu trúc cân bằng rất đẹp khi giá snapshot **`34,000 VND`** nằm **gọn trong `VAL–VAH` của cả 4 khung** và trùng khít **`POC 60D` (`33,928`) / `POC 500D` (`33,911`)**. Cụm **`HVN` `32,940–34,220` (120D)** và **`31,843–35,906` (250D)** tạo đệm hỗ trợ dày. Vùng **`LVN` mỏng cần lưu ý** là **`31,900–33,044` (60D, 1.53% KL)** và **`28,796–31,166` (250D, 2.69% KL)** — chỉ kích hoạt rủi ro trượt giá nếu đánh mất vùng `32,800–33,000`.

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-10` → `2026-12-23`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (nghìn CP) | GTGD (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-10` | 35,600 | 36,300 | 35,000 | 36,100 | 1,036.4 | 36.99 | +0.71 |
| `2026-12-11` | 35,900 | 37,100 | 35,500 | 36,400 | 2,158.5 | 78.93 | **+10.95** |
| `2026-12-14` | 36,400 | 37,000 | 35,500 | 36,600 | 1,324.9 | 48.08 | +3.68 |
| `2026-12-15` | 36,600 | 36,900 | 35,800 | 36,600 | 1,392.6 | 50.45 | +1.83 |
| `2026-12-16` | 36,100 | 36,600 | 35,600 | 35,600 | 1,164.9 | 42.00 | **-11.52** |
| `2026-12-17` | 35,700 | 35,800 | 34,600 | 35,500 | 2,115.8 | 74.30 | +9.66 |
| `2026-12-18` | 35,500 | 35,500 | 34,900 | 35,500 | 1,373.2 | 48.39 | **+16.52** |
| `2026-12-21` | 35,500 | 35,500 | 33,900 | 33,900 | 1,295.3 | 44.60 | **-9.27** |
| `2026-12-22` | 34,000 | 34,500 | 33,600 | 34,000 | 574.7 | 19.56 | +2.97 |
| `2026-12-23` | 34,100 | 34,400 | 33,700 | 34,000 | 537.5 | 18.27 | +4.61 |

*GTGD lấy từ `total_match_value` (÷ `1e9`), ngoại ròng lấy từ `foreign_net_value_total` (÷ `1e9`) trên `market_prices_daily` (10/10 phiên đủ dữ liệu).*

- **Dòng tiền khối ngoại 10 phiên:** Tổng mua ròng **`+30.13 tỷ VND`** (8/10 phiên mua ròng). Hai phiên bán ròng duy nhất (`12-16: -11.52 tỷ` và `12-21: -9.27 tỷ`) đều trùng với các phiên giá giảm mạnh, trong khi ngoại gom tích cực ở các phiên cân bằng/hấp thụ (`12-18: +16.52 tỷ`, `12-11: +10.95 tỷ`, `12-17: +9.66 tỷ`).
- **Phân tích VSA (`12-22 → 12-23`):** Sau nhịp chỉnh từ `36,600` về `33,900`, hai phiên gần nhất biên độ thu hẹp quanh **`33,600–34,500`** với **GTGD cạn kiệt (`18.3–19.6 tỷ`, giảm >55%)**, đồng thời **khối ngoại quay lại mua ròng nhẹ (`+2.97 tỷ` và `+4.61 tỷ`)** → xác nhận tín hiệu **cạn cung ngắn hạn & hấp thụ nhẹ (`No Supply`)** ngay tại tâm `POC 60D/500D` (`~33,920`).

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Accumulation):** **`33,000 – 34,000`** (hội tụ `POC 60D/120D/250D` + `MA100`).
- **Vùng kháng cự ngắn / Điểm kích hoạt Breakout:** **`35,000 – 36,200`** (`MA50`/`MA20`/`MA200` + `HVN 60D`). Vượt `36,200` kèm thanh khoản ≥ `1.5M CP/phiên` xác nhận xu hướng tăng mới.
- **Mục tiêu trung hạn (Target):** **`37,600 – 38,400`** (`HVN 250D`) và **`43,000 – 45,000`** (vùng đỉnh 52W).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng **`32,000`** kèm khối lượng lớn (tiệm cận đáy 52W `30,000`).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) Dòng tiền hoạt động `CFO` 9T/2026 suy giảm mạnh so với cùng kỳ và `FCF` TTM âm **-475.7 tỷ**; (ii) `DIO` tăng vọt lên **314.9 ngày** cần kiểm tra thuyết minh BCTC; (iii) Biên gộp Q3/2026 thu hẹp về **32.74%**; (iv) Giá hiện nằm dưới cụm `MA20/MA50/MA200`.
2. **Đề xuất vị thế (`SATELLITE` — Watchlist):** **ĐƯA VÀO `WATCHLIST` (`is_active = true`) ĐỂ THEO DÕI.** Định giá `P/E (ex-MI) ~ 7.79x`, tiền ròng dương **1,547.2 tỷ**, hiệu suất vượt trội VNINDEX (`+7.04% YTD` vs `-10.03%`) và tín hiệu cạn cung quanh `POC 33.6–34.0k` là nền tảng tốt; chờ xác nhận **`CFO` Q4/2026 hồi phục** hoặc giá **bứt phá qua `35,500–36,200`** kèm dòng tiền trước khi giải ngân.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-24` | `P/E (ex-MI) ~ 7.79x`, `P/B (ex-MI) ~ 1.96x` (giá `34,000`) | **Active (`WATCHLIST / SATELLITE`)** | Đồng bộ lại `ATR(14)` và khối ngoại về đúng mốc `2026-12-23` (do bản ghi `2026-12-24` trên Supabase có `volume = 0`); loại trừ CĐTS (`bsa210 = 2,103.2 tỷ`, `isa21 = 259.3 tỷ TTM`); chờ Q4/2026 |
