# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — CTG

> **Mã cổ phiếu:** `CTG` — Ngân hàng TMCP Công thương Việt Nam (VietinBank)
> **Phân loại doanh nghiệp:** `FINANCIAL — BANK` (Doanh nghiệp Tài chính / Ngân hàng Thương mại Nhà nước — Big 4)
> **Nhóm danh mục neo-fund:** `BANK` / `WATCHLIST` (`public.watchlist.group_type = 'BANK'`, `is_active = true`, `market_tickers.is_watchlist = true`)
> **Lưu ý quy chế:** Chưa nằm trong rổ `CORE`; nếu giải ngân ở sleeve `SATELLITE` sẽ chịu giới hạn trần tỷ trọng và quy tắc `RISK_OFF` bank = `0%` của `neo-fund`.
> **Kỳ dữ liệu cơ bản (Supabase + AlgolabX / BCTC VAS):** FY2021–FY2025 & Q1–Q3/2026 (`as_of: 2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase + AlgolabX):** `2021-01-04` → `2026-12-28` (`market_prices_daily`, 1,491 phiên)
> **Ngày lập / nâng cấp báo cáo:** `2026-12-29`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng AlgolabX |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **27,400 VND** | `get_ticker_snapshot.quote` |
| Số CP lưu hành | **7,766.94 triệu CP** *(AlgolabX: 7,768.76M)* | `profile.overview` / `valuation.algolabx` |
| Vốn hóa ước tính | **212,814.3 tỷ VND** | Hạng **2/28** ngành Ngân hàng (9.4% tỷ trọng) |
| `TOI` TTM / `LNST CĐ mẹ` TTM | **103,564.8 / 42,558.8 tỷ VND** | Tổng Q4/2025 → Q3/2026 |
| `P/B` (**ex-MI**) / `P/E` (**ex-MI**) | **1.03x / 5.00x** | BVPS **26,539 VND** (`MI = 1,294.2 tỷ`, 0.62% VCSH); EPS TTM **5,478 VND** |
| `ROE` (Q3/2026) | **21.26%** *(TTM AlgolabX: 20.51%)* | Hạng **4/28** ngành Ngân hàng (TB ngành `16.3%`) |
| `NIM` / `CASA` / `NPL` / **`LLR`** | **3.03% / 22.67% / 1.20% / 160.4%** | `bank_metrics` (`2026Q3`) |
| `CIR` / `LDR` / `Credit Cost` | **25.08% / 110.14% / 1.47%** | `bank_metrics` (`2026Q3`) |
| Thanh khoản TB 20 phiên | **131.11 tỷ VND/phiên** (`4.49M CP`) | `profile.performance.liquidity` |
| Hoàn thành kế hoạch LNST 2026 | **92.8%** (`31,614.8 / 34,080 tỷ`) | `business_plan` (sau 3 quý) |

**Luận điểm cốt lõi:**
CTG đang ở vùng định giá **rất hấp dẫn so với chất lượng lợi nhuận và vị thế Big 4**: **`P/E ex-MI = 5.00x`** (rẻ thứ **4/26** nhóm Ngân hàng, thấp hơn nhiều TB 1 năm `6.89x` và TB ngành `7.0x`) và **`P/B ex-MI = 1.03x`** (so với TB 1 năm `1.39x`), trong khi **`ROE` đạt `21.26%`** (cao hơn TB ngành `16.3%`), **`NPL` kiểm soát chặt ở `1.20%`**, **`LLR` vượt trội ở `160.4%`** (vượt xa MBB `84.7%` và ACB `90.9%`), và **`CIR` tối ưu `25.08%`**. Dù vậy, giá cổ phiếu đang nằm ngay **đáy 52 tuần (`27,400 VND`, giảm `-32.96%` từ đỉnh `40,869`)** do áp lực bán chủ động ngắn hạn (`buy_pct` 1W `39.2%`, 1M `42.8%`) và động lượng kỹ thuật yếu (`RS 39.79`, `MACD` đảo chiều giảm).

---

## 2. Phân tích Cơ bản (Đặc thù Ngân hàng)

### 2.1. Quy mô Thu nhập & Tăng trưởng (FY2022 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thu nhập lãi thuần (`421900`) | 47,792.0 | 52,957.5 | 62,402.8 | 66,453.2 | 19,385.2 | 20,730.5 | 21,815.8 | **79,891.1** |
| Lãi thuần từ dịch vụ (`423200`) | 5,861.9 | 7,113.7 | 6,696.0 | 6,329.0 | 1,847.0 | 2,268.6 | 2,486.5 | **8,299.1** |
| **Tổng thu nhập HĐ (`TOI`, `421701`)** | 64,117.2 | 70,548.2 | 81,908.7 | 87,294.8 | 25,101.6 | 26,384.6 | 28,654.1 | **103,564.8** |
| Chi phí hoạt động (`OPEX`, `22200`) | -19,194.7 | -20,443.5 | -22,545.9 | -26,552.9 | -6,261.3 | -6,355.6 | -7,185.5 | **-28,966.9** |
| **LN thuần trước DP (`PPOP`, `88888`)** | 44,922.5 | 50,104.7 | 59,362.8 | 60,741.9 | 18,840.3 | 20,029.0 | 21,468.6 | **74,598.0** |
| Chi phí dự phòng (`422900`) | -23,790.6 | -25,115.1 | -27,598.8 | -17,298.1 | -7,700.9 | -5,300.3 | -7,780.1 | **-21,132.3** |
| LNTT (`23800`) | 21,131.9 | 24,989.5 | 31,763.9 | 43,443.8 | 11,139.4 | 14,728.7 | 13,688.5 | **53,465.7** |
| **LNST CĐ mẹ (`23000`)** | 16,923.7 | 19,903.6 | 25,348.2 | 34,604.5 | 8,917.0 | 11,740.1 | 10,834.8 | **42,558.8** |

**Nhận xét tăng trưởng:**
- **Tăng trưởng lợi nhuận vượt trội giai đoạn 2022–2025:** `LNST CĐ mẹ` tăng hơn gấp đôi từ `16,923.7 tỷ` (FY2022) lên `34,604.5 tỷ` (FY2025, **CAGR +26.9%/năm**): FY2023 **+17.6% YoY**, FY2024 **+27.4% YoY**, FY2025 **+36.5% YoY** (nhờ chi phí dự phòng giảm mạnh `-37.3%` từ `27,598.8 tỷ` xuống `17,298.1 tỷ` sau khi đã trích lập dày trong 2022–2024).
- **Lợi nhuận lõi bứt phá mạnh trong 9T/2026:**
  - `NII` tăng liên tục qua từng quý: `19,385.2 tỷ` (Q1) → `20,730.5 tỷ` (Q2, **+6.9% QoQ**) → `21,815.8 tỷ` (Q3, **+5.2% QoQ**; **+27.0% YoY** so với Q3/2025 `17,175.7 tỷ`).
  - `TOI` Q3/2026 lập đỉnh **`28,654.1 tỷ`** (**+27.4% YoY**), **`PPOP`** đạt **`21,468.6 tỷ`** (**+30.3% YoY**).
  - Dù chủ động tăng trích lập dự phòng Q3/2026 lên **`-7,780.1 tỷ`** (+46.8% QoQ), `LNST CĐ mẹ` vẫn đạt **`10,834.8 tỷ`** (**+28.2% YoY** so với Q3/2025 `8,448.8 tỷ`).
  - Lũy kế 9T/2026, `LNST` hợp nhất đạt **`31,614.8 tỷ`** — hoàn thành **92.8%** kế hoạch cả năm (`34,080 tỷ`).

### 2.2. Hiệu quả Sinh lời, NIM, CASA & Chi phí (CIR) — Chuỗi lịch sử FY2021–Q3/2026

*Nguồn kiểm chứng: Supabase `financial_fundamentals.raw_json->'statistics'` (các chỉ tiêu `COF`, `CIR` hiển thị giá trị tuyệt đối theo chuẩn phân tích ngân hàng).*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`NIM`** (`netInterestMargin`) | 3.02% | 2.98% | 2.86% | 2.89% | 2.62% | 2.59% | 2.69% | **2.81%** *(AlgolabX: 3.03%)* |
| Lợi suất TS sinh lãi (`yield`) | 6.11% | 6.52% | 7.17% | 5.76% | 5.65% | 5.60% | 5.87% | **6.29%** |
| Chi phí vốn (`COF`) | 3.27% | 3.73% | 4.55% | 3.07% | 3.25% | 3.23% | 3.40% | **3.73%** |
| **`CASA`** (`casaRatio`) | 20.10% | 20.02% | 22.55% | 24.85% | 25.54% | 24.85% | 23.50% | **23.38%** *(AlgolabX: 22.67%)* |
| **`CIR`** (`costToIncome`) | 32.33% | 29.65% | 28.98% | 27.53% | 30.42% | 24.94% | 24.09% | **25.08%** |
| **`ROE`** | 15.88% | 16.68% | 17.12% | 18.57% | 21.25% | 21.71% | 21.76% | **21.94%** *(AlgolabX: 21.26%)* |
| **`ROA`** | 0.99% | 1.01% | 1.04% | 1.15% | 1.35% | 1.38% | 1.41% | **1.47%** |

**Điểm nhấn phân tích:**
- **`NIM` đã xác nhận tạo đáy và mở rộng liên tục suốt năm 2026:** Từ đáy `2.59%` (Q1/2026) → `2.69%` (Q2) → **`2.81%` (Q3/2026, `+22 bps`)** nhờ lợi suất TS sinh lãi bật tăng **`+69 bps`** (`5.60% → 6.29%`), vượt tốc độ tăng của `COF` (`3.23% → 3.73%`, `+50 bps`).
- **`ROE` tăng trưởng 5 năm liên tiếp không nghỉ:** Từ `15.88%` (FY2021) lên `21.25%` (FY2025) và **`21.94%` (Q3/2026 TTM)**, đồng thời **`ROA`** tăng gần **50%** (`0.99% → 1.47%`).
- **`CIR` tối ưu vượt trội (`25.08%`)** — giảm mạnh từ `32.33%` (FY2021), thấp hơn cả MBB (`26.17%`) và ACB (`31.17%`), nhờ lợi thế quy mô Big 4 và chuyển đổi số.

*So sánh nhanh Q3/2026 với nhóm Core:* `NIM` (AlgolabX `3.03%`) cao hơn ACB (`2.92%`), thấp hơn MBB (`3.92%`); `CASA` (`22.67%`) cao hơn ACB (`19.94%`), thấp hơn MBB (`34.24%`); tăng trưởng LNST YoY **`+28.24%`** vượt trội nhóm Big 4.

### 2.3. Chất lượng Tài sản, Tín dụng & An toàn Vốn

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 1,808,810.9 | 2,032,613.6 | 2,385,387.7 | 2,767,699.3 | 2,924,176.9 | 2,962,003.7 | **2,951,844.8** |
| VCSH hợp nhất (`14000`) | 108,316.3 | 125,871.8 | 148,504.7 | 179,655.0 | 188,692.2 | 200,214.3 | **207,465.6** |
| Lợi ích CĐ thiểu số (`14240`) | 739.4 | 861.2 | 970.7 | 1,206.4 | 1,249.5 | 1,257.8 | **1,294.2** |
| **VCSH CĐ mẹ (`ex-MI`)** | 107,576.9 | 125,010.6 | 147,534.0 | 178,448.6 | 187,442.7 | 198,956.5 | **206,171.3** |
| Cho vay KH gộp (`412100`) | 1,274,843.7 | 1,473,344.6 | 1,721,954.7 | 1,992,272.9 | 2,028,494.6 | 2,092,707.8 | **2,141,457.8** |
| Dự phòng RR cho vay (`412200`) | -29,413.2 | -27,772.9 | -36,664.1 | -34,810.4 | -34,436.4 | -33,594.5 | **-41,352.6** |
| Tiền gửi KH (`413300`) | 1,249,176.0 | 1,410,899.0 | 1,606,316.7 | 1,793,732.1 | 1,824,177.5 | 1,890,809.6 | **1,944,301.0** |
| **`LDR` (gộp/tiền gửi)** | 102.05% | 104.43% | 107.20% | 111.07% | 111.20% | 110.68% | **110.14%** |
| **`NPL` (Nợ xấu nhóm 3–5)** | 1.24% | 1.13% | 1.22% | 1.10% | 1.02% | 1.20% | **1.20%** |
| **Nợ nhóm 2** | — | — | — | — | — | — | **1.08%** |
| **`LLR` (Bao phủ nợ xấu)** | 188.37% | 167.22% | 174.68% | 158.83% | 167.19% | 133.95% | **160.40%** |
| **Chi phí tín dụng (`Credit Cost`)** | 2.01% | 1.83% | 1.73% | 0.93% | 0.85% | 0.95% | **1.02%** *(AlgolabX: 1.47%)* |
| **`CAR`** *(chỉ công bố kỳ năm)* | 8.98% | 9.31% | 9.54% | **9.89%** | *N/A* | *N/A* | *N/A* |

*Ghi chú kiểm chứng: Các chỉ tiêu `NPL`, `LLR`, `Credit Cost`, `CAR` lịch sử FY2022–Q3/2026 lấy từ Supabase (`raw_json->'statistics'`, FY2021: `NPL 1.26%`, `LLR 180.38%`, `CC 1.71%`, `CAR 9.14%`). `CAR` là điểm watch-item đặc thù của Big 4 (`9.89%` FY2025).*

**Đánh giá chất lượng & điểm cần lưu ý:**
- **Quy mô hàng đầu hệ thống:** Tổng tài sản đạt gần **2.95 triệu tỷ VND**, dư nợ cho vay gộp **`2.14 triệu tỷ VND`**, tăng trưởng tín dụng YTD **`+7.44%`** đi cùng tiền gửi tăng **`+8.39%`** — cân đối hơn hẳn các ngân hàng TMCP tư nhân đang có `LDR` thuần 128–130% (ACB `128.4%`, MBB `129.6%`).
- **Bộ đệm dự phòng cực dày (`LLR = 160.4%`):** Trong Q3/2026, CTG nâng số dư dự phòng từ `33,594.5 tỷ` lên **`41,352.6 tỷ`** (+23.1% QoQ), củng cố khả năng chống chịu trước biến động nợ xấu.
- **Lưu ý phương pháp:** Không áp dụng `D/E`, `EV/EBITDA`, hay `FCF` cho báo cáo CTG.

### 2.4. Định giá (`P/B` vs `ROE`, ex-MI), Chính sách Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (loại trừ lợi ích CĐ thiểu số):**
  - `VCSH CĐ mẹ = 207,465.6 - 1,294.2 = 206,171.3 tỷ VND` (`MI` chỉ chiếm **0.62%** VCSH).
  - `BVPS (ex-MI) = 26,539 VND` → **`P/B (ex-MI) = 27,400 / 26,539 = 1.03x`**.
  - `EPS_TTM (ex-MI) = 42,558.8 tỷ / 7,768.76M = 5,478 VND` → **`P/E (ex-MI) = 27,400 / 5,478 = 5.00x`**.
- **Định giá lịch sử 5 năm (Supabase `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (`2026-12-28`, ex-MI) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 10.79x | 9.01x | 11.74x | 8.64x | 7.09x | **9.45x** | **5.00x** *(rẻ hơn TB 5Y `-47%`)* |
| `P/B` | 1.41x | 1.21x | 1.62x | 1.30x | 1.25x | **1.36x** | **1.03x** *(thấp nhất lịch sử 5Y)* |

- **So sánh ngang hàng (`sector_valuation`, `2026-12-28`):**

| Mã | Vốn hóa (tỷ VND) | `P/E` (lần) | `P/B` (lần) | `ROE` (%) | `RS` Score |
| :--- | ---: | :---: | :---: | :---: | :---: |
| **`CTG`** | **212,814** | **5.00x** | **1.03x** | **20.51%** *(21.26% Q3)* | **39.79** |
| `VCB` | 358,043 | 8.59x | 1.41x | 16.43% | 23.85 |
| `BID` | 202,841 | 5.86x | 1.03x | 17.06% | 22.51 |
| `TCB` | 187,077 | 6.53x | 1.00x | 14.51% | 28.15 |
| `VPB` | 179,500 | 5.76x | 0.96x | 15.59% | 30.61 |
| `MBB` | 167,141 | 5.14x | 1.06x | 19.83% | 34.03 |

- **Nhận định:** Trong nhóm 6 ngân hàng lớn nhất Việt Nam, **CTG đang có `P/E` thấp nhất (`5.00x`) và `ROE` cao nhất (`20.5%–21.9%`)**. Cả `P/E` lẫn `P/B` đều ở **mức thấp nhất trong vòng 5 năm** so với TB 5 năm (`9.45x` / `1.36x`).

- **Chính sách cổ tức & tăng vốn (`corporate_events`, 2021–2026):**

| Ngày GDKHQ (`ex_date`) | Loại sự kiện | Chi tiết |
| :---: | :--- | :--- |
| `2026-07-23` | Cổ tức tiền mặt | **450 VND/CP** (năm 2025) |
| `2025-12-17` | **Cổ tức cổ phiếu** | **44.6%** (tăng mạnh vốn tự có) |
| `2025-10-14` | Cổ tức tiền mặt | **450 VND/CP** (năm 2024) |
| `2023-11-30` | Cổ tức cổ phiếu | **11.7%** |
| `2021-12-14` | Cổ tức tiền mặt | **800 VND/CP** (năm 2020) |
| `2021-07-07` | Cổ tức cổ phiếu | **29.1%** |

  *Nhận xét:* CTG ưu tiên **chia cổ tức bằng cổ phiếu tỷ lệ rất lớn (`44.6%` cuối 2025)** nhằm củng cố bộ đệm vốn `CAR` (`9.89%` FY2025), đi kèm tiền mặt duy trì mức thận trọng `450 VND/CP`.

- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **43 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **`140.39 triệu CP`** (giá trị thị trường **`4,208.4 tỷ VND`**), tỷ trọng TB **`4.39%`** (cao nhất **`9.64%`** tại `VCAMDF`) — mức độ đồng thuận tổ chức rất cao trong nhóm Ngân hàng ngoài rổ Core.
  - **Top các quỹ nắm giữ tiêu biểu:**

| Quỹ tổ chức (`fund_code`) | Số CP nắm giữ | Giá trị thị trường (tỷ VND) | Tỷ trọng danh mục |
| :--- | ---: | ---: | :---: |
| `VCAMDF` | 100,000 | 3.00 | **9.64%** |
| `VLGF` | 9,209,742 | 275.83 | 7.80% |
| `VINACAPITAL-VMEEF` | 4,490,320 | 134.49 | 7.05% |
| `VINACAPITAL-VEOF` | 3,410,480 | 102.14 | 6.73% |
| `VINACAPITAL-VDEF` | 845,944 | 25.34 | 6.66% |
| `RVPIF` | 121,245 | 3.63 | 6.11% |
| `VFMVSF` | 16,847,358 | 504.58 | 6.03% |
| `VCBF-BCF` | 3,030,952 | 90.78 | 5.90% |
| `UVEF` | 1,751,922 | 52.47 | 5.59% |
| `VINACAPITAL-VESAF` | 3,931,230 | 117.74 | 5.41% |

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `CTG` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **27,400** | — | Ngay **đáy 52 tuần** (`27,400`) |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | **29,368 / 30,153 / 30,486 / 31,939** | — | **Dưới toàn bộ các đường MA** (chưa phá xu hướng giảm) |
| Đỉnh / Đáy 52 tuần | **40,869 / 27,400** | — | Drawdown **-32.96%** từ đỉnh 52W |
| `RSI(14)` (SMA) | **24.73** | **22.06** | **Vùng quá bán sâu**, nhỉnh nhẹ hơn VNINDEX (+2.67 điểm) |
| `ATR(14)` | **629 VND (2.29%)** | 23.57 pts (1.51%) | Biến động cao hơn thị trường chung |
| Lợi suất `1W` / `1M` / `3M` | -4.86% / -7.12% / **-7.90%** | -3.81% / -5.86% / -12.42% | **Giữ giá 3M tốt hơn VNINDEX (+4.52%)** |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | -17.93% / -22.17% / -20.51% / **+52.79%** | -16.07% / -12.75% / -12.14% / +41.44% | **Vượt trội 3Y (+11.35% vs VNINDEX)** |
| `Beta` (1Y) / Độ lệch chuẩn 1M | **0.88** / **1.35%** | — | Biến động thấp hơn thị trường |
| `RS` Score (ngành) | **39.79** (hạng **18/28**) | — | `RS 1W: 34.38`, `RS 1M: 42.95`, `RS 3M: 45.94` |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` | **+177.08 / +335.85 / -2,900.07 tỷ** | — | **Điểm sáng:** ngoại quay lại mua ròng bền cả 20D lẫn 60D (`fgn_streak`) |
| Tín hiệu kỹ thuật | `MACD` đảo chiều giảm (`2026-11-23`) | — | Cờ tích cực: `fgn_streak`, `pe_cheap`, `profit_improve` |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

*Dữ liệu tính từ lịch sử OHLCV đã điều chỉnh (`market_prices_daily`) bằng `VolumeProfileCalculator(num_bins=50, value_area_pct=0.7)` với `as_of_date = 2026-12-28`.*

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | ---: | ---: | ---: | :--- | :--- | :--- |
| **60D** | 29,250 | **29,600** | 30,950 | 29,350–30,650 (62.24%) | 26,950–29,250 (10.36%) | **Kháng cự ngắn cực dày** tại `29,350–30,650` (62.2% KL); vùng dưới `29,250` là `LVN` rộng |
| **120D** | 29,261 | **30,056** | 31,717 | 29,406–30,995 (51.19%); 31,139–32,006 (24.49%) | 26,950–29,117 (6.10%); 32,439–32,584 (0.85%); 32,728–34,173 (4.43%) | Cung kẹp 6 tháng chiếm **75.7%** KL quanh **`29,406–32,006`** |
| **250D** | 31,081 | **34,418** | 40,297 | 32,988–35,212 (28.01%); 29,492–30,763 (16.52%); 31,081–32,034 (10.06%) | 26,950–29,174 (2.51%); 32,352–32,670 (1.00%); 40,297–42,839 (4.07%) | Rào cản trung gian **`29,492–32,034`**; kháng cự lớn 1 năm **`32,988–35,212`** |
| **500D** | 29,233 | **34,235** | 38,837 | 32,834–35,235 (30.82%); 29,633–30,834 (11.24%); 31,634–32,034 (3.14%) | 22,830–24,831 (1.46%); 28,833–29,233 (0.81%); 39,637–42,839 (3.60%) | Trục cân bằng 2 năm quanh **`34,235`**; dưới `29,233` là vùng `LVN` mỏng |

- **Nhận xét Volume Profile:** Tại giá đóng cửa snapshot **`27,400 VND`**, CTG nằm **dưới `VAL` của cả 4 khung** (`60D: 29,250`, `120D: 29,261`, `250D: 31,081`, `500D: 29,233`) và nằm trong **vùng `LVN` mỏng** (`26,950–29,174` trên 250D chỉ chiếm `2.51%` KL). Do khoảng trống thanh khoản này, nhịp hồi phục kỹ thuật nếu có lực cầu sẽ dễ tiến nhanh lên kiểm định lại mép dưới **`HVN 60D/120D` (`29,350–30,995`)**; ngược lại nếu thủng `26,950` rủi ro trượt giá về cụm hỗ trợ cũ `25,231–25,631` (500D) là đáng kể.

### 3.3. Hành động giá, VSA & Dòng tiền chủ động 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GTGD (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 29,450 | 29,850 | 29,350 | 29,750 | 5.89 | 154.94 | +57.69 |
| `2026-12-16` | 29,600 | 29,900 | 29,550 | 29,800 | 3.86 | 98.71 | +30.28 |
| `2026-12-17` | 29,850 | 29,900 | 29,600 | 29,600 | 3.28 | 64.76 | -7.67 |
| `2026-12-18` | 29,700 | 29,800 | 29,450 | 29,500 | 4.53 | 116.31 | +42.87 |
| `2026-12-21` | 29,500 | 29,550 | 28,800 | 28,800 | 4.22 | 105.59 | +19.54 |
| `2026-12-22` | 28,700 | 28,800 | 28,150 | 28,650 | 6.73 | 191.86 | -21.75 |
| `2026-12-23` | 28,650 | 28,650 | 27,900 | 28,500 | 5.00 | 141.47 | +22.08 |
| `2026-12-24` | 28,100 | 28,350 | 27,500 | 27,800 | 5.36 | 130.67 | +16.25 |
| `2026-12-25` | 27,600 | 28,400 | 26,950 | 28,400 | 9.64 | 220.80 | **+68.25** |
| `2026-12-28` | 28,250 | 28,400 | 27,300 | 27,400 | 5.69 | 153.32 | +32.33 |

*Nguồn: `market_prices_daily` trên Supabase (GTGD khớp lệnh = `total_match_value / 1e9`, Ngoại ròng = `foreign_net_value_total / 1e9`).*

- **Đọc vị VSA & Dòng tiền khối ngoại 10 phiên:** Khối ngoại là **điểm sáng lớn nhất** của CTG khi **mua ròng mạnh `+259.87 tỷ VND` trong 10 phiên (`8 phiên mua / 2 phiên bán`)**, chiếm **`18.9%`** tổng GTGD khớp lệnh (`1,378.43 tỷ`). Ngay cả khi giá gãy nền `29,400` từ `12-21`, ngoại chỉ xả nhẹ `12-22` (`-21.75 tỷ`), sau đó **liên tục gom hấp thụ cung** — nổi bật nhất là phiên **`12-25` (`+68.25 tỷ`)** tạo nến rút chân mạnh từ `26,950` lên `28,400` (`KL 9.64M CP`). Dù phiên `12-28` giá đóng cửa lùi về `27,400`, ngoại vẫn mua ròng **`+32.33 tỷ`**, xác nhận lực hấp thụ cung ngoại rất bền bỉ tại vùng đáy `26,950–27,400`.

**Dòng tiền Mua/Bán Chủ động (Active Flow — AlgolabX đến `2026-12-28`):**

| Khung thời gian | Mua chủ động (CP) | Bán chủ động (CP) | Ròng (CP) | Tỷ lệ mua chủ động (`buy_pct`) |
| :--- | ---: | ---: | ---: | :---: |
| **1W** (5 phiên) | 9,549,400 | 14,814,500 | **-5,265,100** | **39.2%** |
| **1M** (21 phiên) | 36,760,800 | 49,212,100 | **-12,451,300** | **42.8%** |
| **3M** (63 phiên) | 190,902,100 | 223,325,400 | **-32,423,300** | **46.1%** |
| **1Y** (70 phiên) | 209,569,400 | 258,638,300 | **-49,068,900** | **44.8%** |

- Bên bán chủ động vẫn chiếm ưu thế trong ngắn hạn (`1W`: 39.2%, riêng `2026-12-28` là `27.9%`), đối lập với **khối ngoại mua ròng 4/5 phiên gần nhất** (`+117.16 tỷ` trong 5 phiên có dữ liệu `12-22 → 12-28`).

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Theo dõi tạo đáy (Watch Accumulation):** **`26,950 – 27,400`** (đáy phiên rút chân `2026-12-25` & đáy 52W `27,400`, vùng gom chủ động của khối ngoại).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`29,350 – 30,700`** (`MA20` `29,368` → `POC 60D` `29,700–29,950` → `MA50` `30,153` & `POC 120D` `30,200–30,561`). Vượt `30,700` kèm `KL > 7–9M CP/phiên` mới xác nhận thoát nhịp giảm trung hạn.
- **Mục tiêu trung hạn (Target):** **`31,650 – 32,000`** (`MA100`/`MA200` & cụm HVN 120D) → **`33,300 – 34,900`** (`POC 250D`).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`26,950`** kèm khối lượng tăng mạnh (>9–10M CP).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:**
   - **Kỹ thuật chưa xác nhận tạo đáy:** Giá đang test đáy 52 tuần `27,400 VND`, `MACD` còn trạng thái giảm và lực bán chủ động còn cao (`buy_pct` 1W `39.2%`).
   - **Tỷ suất cổ tức tiền mặt thấp hơn nhóm TMCP tư nhân** (`div_yield_pct = 2.68%`) và áp lực giữ lại lợi nhuận để củng cố vốn tự có của ngân hàng quốc doanh.
   - **Sự kiện gần đây:** Thay đổi nhân sự (`2026-11-17`, `2026-12-11`) và hoàn tất chào bán cổ phiếu PHP (`2026-10-01`).
2. **Đề xuất vị thế (`WATCHLIST`):**
   - **Xếp hạng theo dõi:** **ƯU TIÊN CAO** trong nhóm Ngân hàng ngoài rổ `CORE`. Cơ bản thuộc nhóm **đẹp nhất hệ thống** (`ROE 21.3%`, `LLR 160.4%`, `NPL 1.20%`, `CIR 25.1%`, hoàn thành 92.8% kế hoạch năm sau 3 quý) ở mức định giá chiết khấu sâu (`P/E 5.00x`, `P/B 1.03x`).
   - **Chiến lược hành động:** Chưa vội bắt đáy khi chưa có xác nhận dòng tiền; **chờ tín hiệu cân bằng quanh vùng `27,400`** (khi `buy_pct` hồi phục >50% và `RS` vượt trở lại >50) để cân nhắc đưa vào rổ `SATELLITE` hoặc thay thế/bổ sung khi tái cân bằng.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/B (ex-MI) 1.03x`, `P/E (ex-MI) 5.00x` (giá `27,400`) | **Active (`BANK / WATCHLIST`)** | Đã bổ sung đầy đủ chuỗi FY2021–Q3/2026 (`NIM/COF/CIR/NPL/LLR/CAR`), cổ tức (`corporate_events`), đồng thuận 43 quỹ, `RSI(14)/ATR(14)` & VP 60–500D; đồng bộ `public.watchlist` |
