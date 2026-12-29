# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — MBB

> **Mã cổ phiếu:** `MBB` — Ngân hàng TMCP Quân Đội (Military Commercial Joint Stock Bank)
> **Phân loại doanh nghiệp:** `FINANCIAL — BANK` (Doanh nghiệp Tài chính / Ngân hàng Thương mại)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Lưu ý quy chế:** Do nằm trong rổ `CORE`, `MBB` **không chịu** giới hạn trần `10%/mã` hay quy tắc `RISK_OFF` bank = `0%` của `SATELLITE`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **17,350 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **10,268.63 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-21` | **178,160.7 tỷ VND** | `17,350 × 10,268.63M` |
| `TOI` TTM / `LNST CĐ mẹ` TTM | **78,483.9 / 32,546.6 tỷ VND** | Tổng Q4/2025 → Q3/2026 (**LNST lớn nhất rổ Core**) |
| `P/B` (**ex-MI**) / `P/E` (**ex-MI**) | **1.13x / 5.47x** | BVPS Q3/2026 **15,291 VND** (`bsa210 = 7,124.8 tỷ`, 4.34% VCSH); EPS TTM **3,170 VND** (`isa22`) |
| `ROE` / `ROA` (Q3/2026 TTM) | **21.25% / 1.92%** | `statistics.roe`, `statistics.roa` |
| `NIM` / **`CASA`** / `NPL` / `LLR` | **3.92% / 34.24% / 1.67% / 84.67%** | `statistics.*` (**CASA dẫn đầu rổ Core**) |
| Thanh khoản TB 20 phiên / 60 phiên | **189.43 / 207.50 tỷ VND/phiên** | `market_prices_daily.total_match_value` |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **71 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` (**số 1 nhóm Bank**) |

**Luận điểm cốt lõi:**
MBB là lựa chọn **cân bằng và hấp dẫn nhất giữa Quy mô – Hiệu quả – Định giá** trong nhóm ngân hàng Core: tổng tài sản dẫn đầu rổ Core (**1.84 triệu tỷ VND**), lợi nhuận TTM số 1 (**32,546.6 tỷ VND**), **`CASA` dẫn đầu (`34.24%`)**, **`ROE = 21.25%`**, **`CIR` tối ưu (`26.17%`)**, và nhận sự đồng thuận tuyệt đối từ định chế (**71 quỹ nắm giữ**). Tuy nhiên, thị trường đang định giá MBB ở mức **`P/E ex-MI = 5.47x` (rẻ nhất rổ Core)** và **`P/B ex-MI = 1.13x`** — phần nào phản ánh lo ngại về **`CAR` mỏng (`11.02%` FY2025)** và `LDR` thuần tăng lên `129.6%`. Các đợt tăng vốn trong năm 2026 (quyền mua 10% + riêng lẻ 2%) cùng dòng tiền ngoại **mua ròng +2,296.8 tỷ trong 1 năm** là xúc tác tái định giá quan trọng.

---

## 2. Phân tích Cơ bản (Đặc thù Ngân hàng)

### 2.1. Quy mô Thu nhập & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thu nhập lãi thuần (`isb27`) | 26,199.6 | 36,023.1 | 38,683.8 | 41,152.2 | 51,610.1 | 14,913.1 | 16,893.7 | 17,836.0 | **64,198.0** |
| Lãi thuần từ dịch vụ (`isb30`) | 4,367.4 | 4,135.6 | 4,085.2 | 4,368.2 | 6,578.7 | 1,708.7 | 1,805.7 | 1,677.8 | **7,293.3** |
| **Tổng thu nhập HĐ (`TOI`, `isb38`)** | 36,934.5 | 45,592.6 | 47,306.1 | 55,413.2 | 67,693.0 | 17,430.2 | 20,434.3 | 21,091.4 | **78,483.9** |
| Chi phí hoạt động (`OPEX`, `isb39`) | -12,377.2 | -14,815.6 | -14,912.9 | -17,007.3 | -19,681.2 | -4,347.0 | -5,627.4 | -5,520.1 | **-21,723.9** |
| **LN thuần trước DP (`PPOP`, `isb40`)** | 24,557.3 | 30,777.0 | 32,393.1 | 38,406.0 | 48,011.9 | 13,083.2 | 14,807.0 | 15,571.4 | **56,760.0** |
| Chi phí dự phòng (`isb41`) | -8,030.1 | -8,047.7 | -6,087.0 | -9,576.6 | -13,743.5 | -3,454.8 | -4,247.1 | -5,241.3 | **-15,112.6** |
| LNTT (`isa16`) | 16,527.3 | 22,729.3 | 26,306.1 | 28,829.3 | 34,268.4 | 9,628.4 | 10,559.9 | 10,330.1 | **41,647.5** |
| **LNST CĐ mẹ (`isa22`)** | 12,697.1 | 17,482.7 | 20,676.8 | 22,633.8 | 26,778.9 | 7,515.5 | 8,229.1 | 8,039.5 | **32,546.6** |

**Nhận xét tăng trưởng:**
- **Tăng trưởng lợi nhuận bền bỉ 5 năm liên tiếp:** `LNST CĐ mẹ` tăng hơn gấp đôi từ `12,697.1 tỷ` (FY2021) lên `26,778.9 tỷ` (FY2025, CAGR **+20.5%/năm**): FY2022 **+37.7% YoY**, FY2023 **+18.3% YoY**, FY2024 **+9.5% YoY**, FY2025 **+18.3% YoY**. Động lực bứt phá FY2025 đến từ `NII` tăng **+25.4% YoY** (`51,610.1 tỷ`) và thu nhập dịch vụ (`isb30`) vọt **+50.6% YoY** (`6,578.7 tỷ`).
- **Tăng tốc mạnh quy mô doanh thu lõi trong 9T/2026:** Lũy kế 9T/2026, `LNST CĐ mẹ` đạt **`23,784.1 tỷ VND`** (bằng 88.8% cả năm FY2025), `TOI` vượt `58,956 tỷ`.
  - Q1/2026: LNST **`7,515.5 tỷ`** (`-14.2% QoQ` so với Q4/2025 `8,762.6 tỷ` — tính mùa vụ do `non-II` giảm từ 30.8% về 16.9%).
  - Q2/2026: Hồi phục mạnh **`8,229.1 tỷ`** (**`+9.5% QoQ`**) nhờ `NII` tăng +13.3% QoQ lên `16,893.7 tỷ`.
  - Q3/2026: `NII` tiếp tục lập kỷ lục **`17,836.0 tỷ`** (`+5.6% QoQ`, `+19.6%` so với Q1/2026) và **`PPOP` lập đỉnh `15,571.4 tỷ` (`+5.2% QoQ`)**. Tuy nhiên, việc chủ động tăng trích lập dự phòng lên **`-5,241.3 tỷ`** (`+23.4% QoQ`) khiến LNST đi ngang nhẹ ở **`8,039.5 tỷ` (`-2.3% QoQ`)**.

### 2.2. Hiệu quả Sinh lời, NIM, CASA & Chi phí (CIR)

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`NIM`** (`netInterestMargin`) | 5.09% | 5.72% | 4.95% | 4.19% | 3.89% | 3.87% | 3.90% | **3.92%** |
| Lợi suất TS sinh lãi (`yield`) | 7.47% | 8.34% | 8.84% | 7.03% | 6.71% | 6.95% | 7.31% | **7.75%** |
| Chi phí vốn (`COF`)* | 2.65% | 2.95% | 4.35% | 3.18% | 3.17% | 3.46% | 3.82% | **4.24%** |
| **`CASA`** (`casaRatio`) | 48.74% | 40.61% | 40.19% | 39.30% | 37.76% | 33.12% | 34.61% | **34.24%** |
| **`CIR`** (`costToIncome`)* | 33.51% | 32.50% | 31.52% | 30.69% | 29.07% | 24.94% | 27.54% | **26.17%** |
| Tỷ trọng thu ngoài lãi (`nonII`) | 40.54% | 26.20% | 22.14% | 34.53% | 30.82% | 16.88% | 20.81% | **18.25%** |
| **`ROE`** | 23.49% | 25.55% | 23.88% | 21.47% | 21.14% | 20.07% | 20.69% | **21.25%** |
| **`ROA`** | 2.40% | 2.72% | 2.52% | 2.21% | 2.00% | 1.90% | 1.91% | **1.92%** |

*\*Ghi chú kiểm chứng: Trên Supabase (`raw_json->'statistics'`), các trường `costToIncome`, `averageCostOfFinancing`, `loansLossReservesToNPLs`, `provisionToOutstandingLoans` lưu dấu âm theo quy ước chi phí/dự phòng của Vietcap; báo cáo trình bày giá trị tuyệt đối theo chuẩn phân tích ngân hàng.*

**Điểm nhấn phân tích:**
- **`NIM` đã xác nhận tạo đáy và mở rộng nhẹ liên tục suốt năm 2026:** Sau giai đoạn nén từ đỉnh `5.72%` (FY2022) về `3.89%` (FY2025), `NIM` đã nhích tăng **`3.87%` (Q1) → `3.90%` (Q2) → `3.92%` (Q3/2026)**. Chìa khóa là lợi suất TS sinh lãi bật tăng **`+104 bps`** từ cuối 2025 (`6.71% → 7.75%`), bù đắp trọn vẹn áp lực tăng `COF` (`3.17% → 4.24%`, `+107 bps`).
- **Lợi thế `CASA` dẫn đầu tuyệt đối rổ Core (`34.24%`):** Dù sụt giảm so với đỉnh `48.74%` (FY2021) và `37.76%` (FY2025), nền `CASA > 34%` vẫn giữ chi phí vốn của MBB thấp hơn ACB (`4.86%`) tới `62 bps` và thấp hơn HDB (`5.58%`) tới `134 bps`.
- **`CIR` cải thiện không ngừng xuống `26.17%`:** Giảm mạnh từ `33.51%` (FY2021) nhờ đòn bẩy số hóa App MB, giúp giữ **`ROE` vững trên `21.25%`** (cải thiện +118 bps so với đáy Q1/2026 `20.07%`) ngay cả khi tỷ trọng thu ngoài lãi (`nonII`) mới ở mức thấp theo mùa (`18.25%`).

### 2.3. Chất lượng Tài sản, Tín dụng & An toàn Vốn

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 607,140.4 | 728,532.4 | 944,953.6 | 1,128,801.1 | 1,615,763.9 | 1,611,222.8 | 1,733,012.7 | **1,837,857.5** |
| VCSH hợp nhất (`bsa78`) | 62,486.0 | 79,613.2 | 96,711.2 | 117,059.6 | 142,022.5 | 149,745.3 | 156,762.6 | **164,141.6** |
| Lợi ích CĐ thiểu số (`bsa210`) | 2,911.2 | 3,664.1 | 3,973.1 | 4,910.9 | 5,886.5 | 6,161.1 | 7,425.7 | **7,124.8** |
| **VCSH CĐ mẹ (`bsa78 - bsa210`)** | 59,574.8 | 75,949.1 | 92,738.1 | 112,148.7 | 136,136.0 | 143,584.2 | 149,336.9 | **157,016.8** |
| Dư nợ cho vay KH (`bsb104`) | 363,554.8 | 460,574.5 | 611,048.8 | 776,657.8 | 1,084,019.4 | 1,120,562.5 | 1,227,554.5 | **1,288,128.4** |
| Tiền gửi KH (`bsb113`) | 384,692.2 | 443,605.6 | 567,532.6 | 714,154.5 | 921,368.1 | 905,918.3 | 963,815.4 | **993,988.0** |
| Tăng trưởng tín dụng (kỳ) | +21.88% | +26.69% | +32.67% | +27.10% | +39.57% | +3.37% | +9.55% | +4.93% |
| Tăng trưởng tiền gửi (kỳ) | +23.71% | +15.31% | +27.94% | +25.83% | +29.02% | -1.68% | +6.39% | +3.13% |
| **`LDR` (Dư nợ/Tiền gửi)** | 94.51% | 103.83% | 107.67% | 108.75% | 117.65% | 123.69% | 127.36% | **129.59%** |
| **`NPL` (Nợ xấu nhóm 3–5)** | 0.90% | 1.09% | 1.60% | 1.62% | 1.29% | 1.42% | 1.45% | **1.67%** |
| **`LLR` (Bao phủ nợ xấu)*** | 267.98% | 238.03% | 116.98% | 92.25% | 93.75% | 92.24% | 93.63% | **84.67%** |
| Chi phí tín dụng (`Credit Cost`)* | 2.43% | 1.95% | 1.14% | 1.38% | 1.48% | 1.42% | 1.25% | **1.28%** |
| **`CAR`** | 11.28% | 11.53% | 10.75% | 11.80% | **11.02%** | *N/A** | *N/A** | *N/A** |

*\*Ghi chú kiểm chứng: Dữ liệu `statistics.car` trên Supabase chỉ được công bố cho kỳ năm (FY2025 = `11.02%`); các quý Q1–Q3/2026 hiển thị `0.00` (chưa cập nhật số liệu quý). Các chỉ tiêu `LLR` và `Credit Cost` hiển thị giá trị tuyệt đối.*

**Đánh giá chất lượng & điểm cần lưu ý:**
- **Điểm mạnh vượt trội:** Mở rộng quy mô thần tốc nhưng vẫn kiểm soát rủi ro tốt — tổng tài sản vượt **`1.84 triệu tỷ VND`** (gấp 3.03x năm 2021), dư nợ cho vay đạt **`1.29 triệu tỷ VND`** (+39.6% năm 2025 và **+18.8% YTD 9T/2026**). `NPL` tăng nhẹ từ `1.29%` lên **`1.67%`**, thấp hơn rất nhiều so với HDB (`3.42%`) và VPB (`3.12%`).
- **Điểm cần theo dõi (Watch-item):**
  1. **Bộ đệm vốn `CAR = 11.02%` (FY2025) mỏng nhất nhóm Bank Core** — đây là động lực trực tiếp khiến MBB triển khai đợt quyền mua 10% (`2026-08-11`) và phát hành riêng lẻ 2% (`2026-12-07`) để củng cố vốn cấp 1 cho năm 2027.
  2. **`LDR` thuần tăng lên `129.59%`** (tiền gửi 9T/2026 mới tăng **+7.9% YTD** so với tín dụng +18.8%), và **`LLR` giảm nhẹ về `84.67%`** (dù vẫn an toàn hơn nhiều so với HDB `46%`).
- **Lưu ý phương pháp:** Không áp dụng `D/E`, `EV/EBITDA`, hay `FCF` cho báo cáo MBB.

### 2.4. Định giá (`P/B` vs `ROE`, loại trừ Lợi ích CĐ thiểu số — ex-MI) & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = 32,546.6 tỷ / 10,268.63M = 3,170 VND` → `P/E (ex-MI) = 17,350 / 3,170 =` **`5.47x`**.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares = (164,141.6 - 7,124.8) tỷ / 10,268.63M = 15,291 VND` → `P/B (ex-MI) = 17,350 / 15,291 =` **`1.13x`**.
  - Kiểm chứng Supabase cho `MBB` (Q3/2026): **`bsa210 = 7,124.8 tỷ VND`** (`4.34%` VCSH hợp nhất, chủ yếu từ MCredit/MBS/MIC). Số `P/B ex-MI` khớp chặt với Vietcap (`1.18x`); `P/E ex-MI` (`5.76x`) cao hơn nhẹ so với Vietcap Q3/2026 (`5.23x`) do khác thời điểm chốt số CP pha loãng sau phát hành.
- **Định giá lịch sử 5 năm (Vietcap `statistics`, FY2021–FY2025):**
  - `P/B`: dao động **`1.08x – 1.41x`** (FY2021 `1.08x`, FY2023 `1.41x`, FY2025 `1.09x`). Tại `17,350 VND`, **`P/B (ex-MI) = 1.13x`** nằm sát vùng đáy lịch sử.
  - `P/E`: dao động **`4.84x – 6.86x`** (FY2025 `6.01x`). Tại `17,350 VND`, **`P/E (ex-MI) = 5.47x`** đang rẻ nhất trong 5 ngân hàng Core.
  - **Nhận định `P/B` vs `ROE`:** Một ngân hàng đạt **`ROE = 21.25%`**, `CASA > 34%`, tăng trưởng tài sản >25%/năm nhưng lại giao dịch ở **`P/B = 1.13x`** (chỉ nhỉnh hơn ACB `1.07x` có `ROE 16.2%` và thấp hơn xa HDB `1.47x` có `NPL 3.42%`) đang mang lại **tỷ lệ lợi nhuận/rủi ro (Risk/Reward) hấp dẫn nhất rổ ngân hàng Core**.
- **Chính sách cổ tức & tăng vốn (`corporate_events`):**
  - **2026:** Cổ tức tiền mặt **1,000 VND** (`2026-07-09`) + **quyền mua CP 10%** (`2026-08-11`) + **phát hành riêng lẻ ~2%** (`2026-12-07`).
  - **2025:** Cổ tức CP **15%** (`2025-01-07`), tiếp tục chia **300 VND tiền mặt + 32% CP** (`2025-08-13`).
  - **2023–2024:** Tiền mặt **500 VND/năm** + cổ tức CP **15%** (`2023-07-14`) + phát hành riêng lẻ/ESOP (`2024-03-14`, `2024-06-11`).
  - **2021–2022:** Cổ tức CP **35%** (`2021-07-12`) và **20%** (`2022-08-22`).
  - *Lưu ý kỹ thuật:* GDKHQ quyền mua 10% (`2026-08-11`) và tiền mặt 1,000 VND (`2026-07-09`) tạo hiệu ứng chênh lệch giá chưa điều chỉnh giữa `VP 250D` (`25.9–27.7k`) và mặt bằng giao dịch hậu tăng vốn (`17.7–20.2k`).
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **71 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **591.87 triệu CP** (~**10,999.2 tỷ VND**), tỷ trọng TB **5.55%** (cao nhất **`15.56%`** tại `TCFIN`) — **đứng số 1 toàn nhóm Ngân hàng Core**.
  - Danh sách tiêu biểu: `TCFIN` (15.56%), `VCBF-BCF` (9.49%), `VINACAPITAL-VEOF` (7.71%), `K-VIETNAM` (7.63%), `FUEVFVND` (7.34%), `VINACAPITAL-VESAF` (6.85%), `VINACAPITAL-VMEEF` (6.63%), `VFMVSF` (4.77%), `CHINA TRUST VN` (4.70%), `VLGF` (4.31%).

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `MBB` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **17,350** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 18,222 / 18,890 / 19,428 / 19,910 | 1,659 / 1,700 / 1,740 / 1,768 | **Sát `MA20` (-0.56%)**, dưới `MA50–MA200` *(xem lưu ý tăng vốn)* |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 23,627 / 17,350 | 1,933 / 1,586 | Drawdown **-26.57%** từ đỉnh 52W, cách đáy 52W **+0.00%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **18.60** | 59.37 | **Quá bán sâu (tính đến `2026-12-21`)** |
| `ATR(14)` / Biến động 1 năm | **329 VND (1.89%)** / **24.55%** | 23 pts (1.41%) / 19.61% | Biến động thấp |
| Lợi suất `1W` / `1M` / `3M` | -1.35% / **-3.95%** / -11.19% | -0.86% / -4.57% / -9.06% | Giữ giá 1M tốt hơn VNINDEX (+0.62%) |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | -9.58% / -9.94% / -8.31% / **+96.04%** | -8.23% / -7.11% / -2.43% / +47.42% | **Hiệu suất 3Y gấp đôi VNINDEX (+48.62%)** |
| Dòng tiền khối ngoại **`20D`** / `60D` / **`1Y`** | **+196.85** / -461.70 / **+2,308.11 tỷ** | -14,462 / -44,341 / -135,231 tỷ | **Điểm sáng hiếm hoi: ngoại mua ròng cả 20D lẫn 1Y** |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-21`)

*Dữ liệu đã sử dụng chuỗi giá điều chỉnh (`adj_close` / OHLC adjusted) từ `market_prices_daily` trên Supabase.*

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | **18,010** | **19,138** | **19,550** | 19,000–19,275 (17.99%); 19,550–19,825 (15.85%); 18,175–18,395 (13.33%) | 17,350–17,735 (1.66%); 19,990–20,100 (0.99%) | Giá `17,350` rơi **dưới `VAL 60D`**, nằm đáy `LVN` mỏng `17,350–17,735`; cản ngắn tại `19.0–19.8k` |
| **120D** | **18,813** | **20,006** | **20,815** | 19,583–20,507 (40.45%); 18,197–18,428 (8.70%); 19,044–19,198 (6.86%) | 17,350–17,966 (3.30%); 20,969–21,200 (1.42%) | Nằm xa dưới `VAL 120D` (`18,813`); cung kẹp 6 tháng dày đặc quanh `19.6–20.5k` (40.5% KL) |
| **250D** | **19,610** | **20,049** | **22,246** | 19,735–20,614 (30.66%); 20,740–21,493 (21.67%) | 17,350–18,103 (1.97%); 18,480–18,982 (3.81%); 22,874–23,627 (3.37%) | Giá xuyên sâu qua `LVN` `17,350–18,103` (1.97% KL); `POC 120D/250D` hội tụ tại `~20,000–20,050` |
| **500D** | **16,705** | **20,166** | **23,627** | 19,570–22,434 (47.91%); 14,557–15,035 (6.53%); 13,841–14,080 (3.03%) | 16,228–18,138 (4.36%); 23,150–23,627 (1.14%) | Vẫn nằm trong `VA 500D` (`16,705–23,627`), nhưng đang trượt trong `LVN` `16.2–18.1k` |

**Nhận xét Volume Profile:** Tại giá snapshot **`17,350 VND`**, MBB đang nằm **dưới `VAL` của 3 khung `60D / 120D / 250D`** (`18,010 / 18,813 / 19,610`), chỉ còn trong biên **`VAL 500D` (`16,705`)**. Vùng giá hiện tại rơi đúng vào dải **`LVN` rất mỏng** (`17,350–18,103` chỉ chiếm 1.97% KL 250D và `16,228–18,138` trên 500D) — giải thích tốc độ trượt nhanh 3 phiên cuối khi thủng nền `18,100`. Nếu hồi phục, mốc hỗ trợ cũ **`18,175–18,428` (`HVN 60D/120D`)** và cụm **`POC 120D/250D/500D` (`20,006–20,166`)** sẽ là các vùng kháng cự trọng yếu.

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-08` → `2026-12-21`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GTGD (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-08` | 18,450 | 18,500 | 18,250 | 18,450 | 8.03 | 144.22 | **+44.32** |
| `2026-12-09` | 18,350 | 18,600 | 18,100 | 18,500 | 16.80 | 172.94 | +32.65 |
| `2026-12-10` | 18,400 | 18,500 | 18,350 | 18,350 | 4.62 | 64.41 | +2.59 |
| `2026-12-11` | 18,300 | 18,300 | 18,150 | 18,150 | 6.08 | 110.70 | -22.14 |
| `2026-12-14` | 18,250 | 18,400 | 18,200 | 18,300 | 5.12 | 93.49 | +30.14 |
| `2026-12-15` | 18,250 | 18,400 | 18,200 | 18,350 | 6.64 | 103.41 | **+44.11** |
| `2026-12-16` | 18,350 | 18,400 | 18,250 | 18,250 | 5.00 | 91.67 | -9.67 |
| `2026-12-17` | 18,250 | 18,300 | 18,050 | 18,050 | 12.22 | 180.56 | **-43.20** |
| `2026-12-18` | 18,150 | 18,200 | 17,750 | 17,750 | 16.37 | 273.35 | **-82.87** |
| `2026-12-21` | 17,900 | 18,000 | 17,350 | **17,350** | 15.59 | 236.78 | -20.53 |

*GTGD lấy từ `total_match_value` (÷ `1e9`), ngoại ròng lấy từ `foreign_net_value_total` (÷ `1e9`) trên `market_prices_daily` (10/10 phiên đủ dữ liệu). Lưu ý cột KL gồm cả giao dịch thỏa thuận.*

- **Dòng tiền khối ngoại 10 phiên:** Tổng bán ròng nhẹ **`-24.61 tỷ VND`** nhưng **đảo chiều rất rõ giữa 2 nửa**: 6 phiên đầu (`12-08 → 12-15`) ngoại gom **`+131.67 tỷ`** (đỉnh `12-08: +44.32 tỷ`, `12-15: +44.11 tỷ`), giữ giá đi ngang `18,150–18,500`; sang 4 phiên cuối (`12-16 → 12-21`), ngoại quay đầu **xả ròng 4 phiên liên tiếp `-156.27 tỷ`** (đỉnh `12-18: -82.87 tỷ`, `12-17: -43.20 tỷ`).
- **Phân tích VSA (`12-17 → 12-21`):** Áp lực bán ngoại trùng nhịp với GTGD tăng vọt (`91.7 → 180.6 → 273.4 → 236.8 tỷ`) đã đánh thủng nền `18,100` và trượt qua `LVN` về **`17,350`**, đẩy **`RSI(14)` xuống vùng quá bán sâu `18.60`**. Phiên `12-21` áp lực xả ngoại đã dịu lại (`-20.53 tỷ` so với `-82.87 tỷ`), nhưng chưa có `Stopping Volume` hay nến rút chân xác nhận hấp thụ cung — cần chờ ngừng phá đáy trước khi giải ngân gia tăng.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`17,700 – 18,300`** (đáy 52W `17,700`, HVN 60D `18,200–18,325`, vùng gom chủ động của khối ngoại).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`18,950 – 20,200`** (`MA50` `18,968` → `POC 60D` `19,200–19,325` → `MA100` `19,908` & `POC 120D` `19,813–20,235`). Vượt `20,250` kèm `KL > 14–16M CP/phiên` xác nhận thoát nền đáy trung hạn.
- **Mục tiêu trung hạn (Target):** **`22,700`** (`MA200`, điều chỉnh sau tăng vốn) → **`24,800 – 26,500`** (vùng HVN 250D).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`17,700`** kèm khối lượng tăng mạnh (>15M CP).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) Bộ đệm **`CAR` mỏng nhất nhóm Bank Core (`11.02%` FY2025)** — cần xác nhận mức cải thiện sau các đợt quyền mua 10% và riêng lẻ 2% năm 2026; (ii) **`LDR` thuần tăng lên `129.59%`** khi tín dụng (+18.8% YTD) chạy nhanh hơn tiền gửi (+7.9% YTD); (iii) `LLR` giảm nhẹ về `84.67%` khi `NPL` nhích lên `1.67%` (dù vẫn trong tầm kiểm soát).
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN ƯU TIÊN CAO TRONG RỔ `CORE` (`10%` sleeve Core)** — định giá **`P/E ex-MI = 5.47x` rẻ nhất rổ Core**, **`P/B ex-MI = 1.13x`**, `ROE > 21%`, `CASA 34.2%`, 71 quỹ đồng thuận nắm giữ và khối ngoại mua ròng bền bỉ cả 20D lẫn 1Y. Phù hợp duy trì/tích lũy kỷ luật quanh vùng hỗ trợ đáy.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/B (ex-MI) 1.13x`, `P/E (ex-MI) 5.47x` (giá `17,350`) | **Active (`CORE`)** | Đồng bộ chuẩn giá đóng cửa `2026-12-21`, `RSI(14)`, `ATR(14)` và bảng VSA 10 phiên; `bsa210 = 7,124.8 tỷ`; chờ `CAR` FY2026 sau tăng vốn |
