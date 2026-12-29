# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — TCB

> **Mã cổ phiếu:** `TCB` — Ngân hàng TMCP Kỹ Thương Việt Nam (Techcombank)
> **Phân loại doanh nghiệp:** `FINANCIAL — BANK` (Doanh nghiệp Tài chính / Ngân hàng Thương mại)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Lưu ý quy chế:** Do nằm trong rổ `CORE`, `TCB` **không chịu** giới hạn trần `10%/mã` hay quy tắc `RISK_OFF` bank = `0%` của `SATELLITE`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **19,450 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **10,629.36 triệu CP** | `statistics.numberOfSharesMktCap` *(sau chia cổ tức CP 50% `2026-10-29`)* |
| Vốn hóa ước tính tại `2026-12-21` | **206,741.1 tỷ VND** | `19,450 × 10,629.36M` (**lớn nhất rổ Bank Core**) |
| `TOI` TTM / `LNST CĐ mẹ` TTM | **59,998.5 / 28,639.6 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`financial_fundamentals`) |
| `P/B` (**ex-MI**) / `P/E` (**ex-MI**) | **1.18x / 7.70x** | BVPS **17,601 VND** (`bsa210 = 10,237.7 tỷ`, 5.19%); EPS TTM **2,694 VND** |
| `ROE` / `ROA` (Q3/2026 TTM) | **15.22% / 2.30%** | `statistics.roe`, `statistics.roa` (**ROA cao nhất nhóm Bank Core**) |
| `NIM` / `CASA` / `NPL` / `LLR` | **3.65% / 32.53% / 1.27% / 107.10%** | `statistics.*` (**LLR duy nhất >100% nhóm Bank Core**) |
| Thanh khoản TB 20 phiên / 60 phiên | **255.13 / 428.57 tỷ VND/phiên** | `market_prices_daily.total_match_value` |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **64 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` |

**Luận điểm cốt lõi:**
TCB sở hữu **nền tảng bảng cân đối và chất lượng tài sản vững mạnh nhất nhóm ngân hàng Core**: **`ROA = 2.30%`** (số 1 nhóm), **`LLR = 107.10%`** (ngân hàng duy nhất >100%), **`Credit Cost = 0.41%`** (thấp nhất), **`CAR` FY2025 = `14.61%`**, **`CASA = 32.53%`** và **cơ cấu thu ngoài lãi/dịch vụ vượt trội** (`NFI` Q3/2026 đạt `3,614.7 tỷ`, `TTM = 12,996.3 tỷ`). Sau giai đoạn điều chỉnh lợi nhuận năm 2023, TCB đã tăng trưởng đều 3 năm liên tiếp và **tăng tốc mạnh trong 9T/2026** (`LNST CĐ mẹ` Q3/2026 **+23.7% YoY**). Ở vùng giá **`20,750 VND` (`P/B ex-MI = 1.18x`, `P/E ex-MI = 7.70x`)**, cổ phiếu đang được **khối ngoại mua ròng mạnh trở lại (+380.1 tỷ / 20D, +292.1 tỷ / 60D)** và phòng thủ tốt nhất nhóm ngân hàng Core 6 tháng qua.

---

## 2. Phân tích Cơ bản (Đặc thù Ngân hàng)

### 2.1. Quy mô Thu nhập & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thu nhập lãi thuần (`isb27`) | 26,698.6 | 30,289.8 | 27,691.1 | 35,508.0 | 38,155.1 | 9,522.1 | 10,763.0 | 11,700.0 | **42,773.1** |
| Lãi thuần từ dịch vụ (`isb30`) | 6,382.2 | 8,152.6 | 8,714.9 | 8,042.2 | 8,772.0 | 3,148.5 | 3,662.2 | 3,614.7 | **12,996.3** |
| **Tổng thu nhập HĐ (`TOI`, `isb38`)** | 37,076.3 | 40,527.2 | 40,061.1 | 46,990.4 | 53,391.1 | 13,674.3 | 14,941.8 | 16,587.7 | **59,998.5** |
| Chi phí hoạt động (`OPEX`, `isb39`) | -11,173.4 | -13,023.1 | -13,251.8 | -15,369.7 | -16,432.4 | -3,869.0 | -4,620.1 | -5,295.2 | **-18,608.4** |
| **LN thuần trước DP (`PPOP`, `isb40`)** | 25,902.9 | 27,504.1 | 26,809.3 | 31,620.7 | 36,958.7 | 9,805.3 | 10,321.7 | 11,292.5 | **41,390.2** |
| Chi phí dự phòng (`isb41`) | -2,664.6 | -1,936.3 | -3,921.1 | -4,082.3 | -4,420.6 | -935.3 | -651.6 | -917.1 | **-3,321.6** |
| LNTT (`isa16`) | 23,238.3 | 25,567.8 | 22,888.2 | 27,538.4 | 32,538.1 | 8,870.0 | 9,670.0 | 10,375.4 | **38,068.6** |
| **LNST CĐ mẹ (`isa22`)** | 18,052.3 | 20,150.4 | 18,003.8 | 21,522.9 | 25,290.2 | 6,671.1 | 7,350.1 | 7,942.9 | **28,639.6** |

*Ghi chú: Số liệu Q4/2025 được tính trong TTM: `NII = 10,788.0`, `NFI = 2,570.9`, `TOI = 14,794.8`, `OPEX = -4,824.0`, `PPOP = 9,970.8`, `Dự phòng = -817.6`, `LNTT = 9,153.2`, `LNST CĐ mẹ = 6,675.6` tỷ VND.*

**Nhận xét tăng trưởng:**
- **Chu kỳ tăng trưởng dài hạn rất bền bỉ:** Từ FY2021 đến FY2025, `TOI` tăng từ `37,076.3 tỷ` lên `53,391.1 tỷ` (**CAGR ~9.5%**); riêng `LNST CĐ mẹ` FY2025 tăng **+17.5% YoY** (`25,290.2 tỷ` vs `21,522.9 tỷ`). Sang TTM Q3/2026, `TOI` đã tiệm cận mốc **60 nghìn tỷ VND** (`+12.4%` so với FY2025) và `LNST CĐ mẹ` đạt **28,639.6 tỷ VND** (`+13.2%` so với FY2025).
- **Động lực 9T/2026 tăng tốc rõ nét cả về lãi và phí:**
  - **Q1/2026:** `NII` **+14.7% YoY** (`9,522.1 tỷ` vs `8,305.4 tỷ`), `TOI` **+17.8% YoY**, `LNST CĐ mẹ` **+12.2% YoY** (`6,671.1 tỷ` vs `5,948.0 tỷ`).
  - **Q2/2026:** `NII` **+17.8% YoY** (`10,763.0 tỷ` vs `9,137.1 tỷ`), `TOI` **+17.3% YoY**, `LNST CĐ mẹ` **+17.7% YoY** và **+10.2% QoQ** (`7,350.1 tỷ`).
  - **Q3/2026:** `NII` đạt đỉnh lịch sử **11,700.0 tỷ** (**+17.9% YoY**, **+8.7% QoQ**), `TOI` đạt **16,587.7 tỷ** (**+16.5% YoY**, **+11.0% QoQ**), `LNST CĐ mẹ` đạt **7,942.9 tỷ** (**+23.7% YoY**, **+8.1% QoQ**) nhờ **`NFI` duy trì trên 3.6 nghìn tỷ/quý** (+59.5% YoY trong Q3/2026) và chi phí dự phòng kiểm soát rất thấp (`-917.1 tỷ`, giảm 38.8% YoY).

### 2.2. Hiệu quả Sinh lời, NIM, CASA & Chi phí (CIR)

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`NIM`** (`netInterestMargin`) | 5.79% | 5.32% | 4.03% | 4.24% | 3.76% | 3.67% | 3.63% | **3.65%** |
| Lợi suất TS sinh lãi (`yield`) | 7.70% | 7.86% | 8.26% | 7.18% | 6.70% | 6.78% | 7.03% | **7.45%** |
| Chi phí vốn (`COF`)* | 2.16% | 2.83% | 4.63% | 3.28% | 3.34% | 3.58% | 3.90% | **4.36%** |
| **`CASA`** (`casaRatio`) | 50.47% | 36.96% | 39.91% | 37.35% | 35.87% | 32.65% | 35.02% | **32.53%** |
| **`CIR`** (`costToIncome`)* | 30.14% | 32.76% | 33.08% | 32.71% | 30.78% | 28.29% | 30.92% | **31.92%** |
| Tỷ trọng thu ngoài lãi (`nonII`)** | 38.85% | 35.01% | 44.55% | 32.16% | 39.83% | 43.61% | 38.78% | **41.76%** |
| **`ROE`** | 21.97% | 19.80% | 14.85% | 15.57% | 15.85% | 14.71% | 14.76% | **15.22%** |
| **`ROA`** | 3.65% | 3.22% | 2.35% | 2.38% | 2.39% | 2.29% | 2.27% | **2.30%** |

*\*Ghi chú kiểm chứng: Trên Supabase (`raw_json->'statistics'`), các trường `costToIncome`, `averageCostOfFinancing`, `loansLossReservesToNPLs`, `provisionToOutstandingLoans` lưu dấu âm theo quy ước chi phí/dự phòng của Vietcap; báo cáo trình bày giá trị tuyệt đối theo chuẩn phân tích ngân hàng.*
*\*\*Chỉ tiêu `nonII` trích theo trường `non_ii_pct` của Vietcap trên Supabase (khác công thức `(TOI - NII)/TOI` thuần, đạt `29.47%` tại Q3/2026).*

**Điểm nhấn phân tích:**
- **`NIM` tạo nền ổn định quanh `3.63%–3.67%`:** Sau khi nén từ vùng đỉnh `5.79%` (FY2021) xuống `3.76%` (FY2025), `NIM` Q3/2026 nhích nhẹ lên **`3.65%`** (+2 bps QoQ) do lợi suất TS sinh lãi tăng nhanh (+67 bps từ Q1 lên **`7.45%`**), bù đắp phần lớn áp lực tăng chi phí vốn (`3.58% → 4.36%`).
- **`CASA` giảm về `32.53%`** (từ mức `35.87%` cuối 2025 và đỉnh `50.47%` năm 2021), nhưng vẫn là **một trong 2 ngân hàng dẫn đầu toàn hệ thống về tỷ lệ tiền gửi không kỳ hạn** (chỉ sau `MBB` `34.24%`), tạo lợi thế chi phí vốn dài hạn (`COF = 4.36%`, thấp hơn hẳn `VPB` `5.60%` hay `ACB` `4.86%`).
- **Đa dạng hóa nguồn thu xuất sắc:** Tỷ trọng thu ngoài lãi theo Vietcap duy trì quanh **`39%–44%`**, giúp **`ROA` đạt `2.30%`** (số 1 nhóm Bank Core). **`CIR` ổn định `~31.9%`** hỗ trợ đệm `PPOP` dày (`41,390.2 tỷ` TTM).

### 2.3. Chất lượng Tài sản, Tín dụng & An toàn Vốn

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 568,729.0 | 699,032.5 | 849,482.0 | 978,798.5 | 1,192,344.1 | 1,190,453.8 | 1,273,076.9 | **1,318,165.1** |
| VCSH hợp nhất (`bsa78`) | 93,041.5 | 113,425.0 | 131,616.1 | 147,939.6 | 179,501.4 | 186,682.8 | 188,997.2 | **197,324.6** |
| Lợi ích CĐTS (`bsa210`) | 846.9 | 1,128.9 | 1,316.8 | 2,520.5 | 9,456.9 | 9,787.1 | 9,834.9 | **10,237.7** |
| **VCSH CĐ mẹ (`bsa78 - bsa210`)** | 92,194.6 | 112,296.1 | 130,299.2 | 145,419.2 | 170,044.5 | 176,895.7 | 179,162.3 | **187,087.0** |
| Dư nợ cho vay KH (`bsb104`) | 347,341.2 | 420,523.7 | 518,641.6 | 631,725.0 | 767,617.1 | 796,864.0 | 847,335.6 | **868,473.4** |
| Tiền gửi KH (`bsb113`) | 314,752.5 | 358,403.8 | 454,660.8 | 533,392.4 | 618,911.5 | 599,808.2 | 662,447.7 | **661,390.2** |
| Tăng trưởng tín dụng (kỳ) | +25.16% | +21.07% | +23.33% | +21.80% | +21.51% | +3.81% | +6.33% | +2.49% |
| Tăng trưởng tiền gửi (kỳ) | +13.44% | +13.87% | +26.86% | +17.32% | +16.03% | -3.09% | +10.44% | -0.16% |
| **`LDR`** (Dư nợ / Tiền gửi KH) | 110.35% | 117.33% | 114.07% | 118.44% | 124.03% | 132.85% | 127.91% | **131.31%** |
| **`NPL`** (Nợ xấu nhóm 3–5) | 0.66% | 0.72% | 1.16% | 1.12% | 1.07% | 1.09% | 1.08% | **1.27%** |
| **`LLR`** (Bao phủ nợ xấu)* | 162.85% | 157.34% | 102.15% | 113.94% | 128.05% | 129.39% | 125.64% | **107.10%** |
| Chi phí tín dụng (`Credit Cost`)* | 0.85% | 0.50% | 0.84% | 0.71% | 0.63% | 0.56% | 0.49% | **0.41%** |
| **`CAR`** | 15.04% | 15.18% | 14.35% | 15.40% | **14.61%** | *N/A** | *N/A** | *N/A** |

*\*Ghi chú kiểm chứng: Dữ liệu `statistics.car` trên Supabase chỉ công bố cho kỳ năm (FY2025 = `14.61%`); các quý Q1–Q3/2026 hiển thị `0.00` (chưa cập nhật số liệu quý). Các chỉ số `LLR`, `Credit Cost` trình bày theo giá trị tuyệt đối.*

**Đánh giá chất lượng & điểm cần lưu ý:**
- **Điểm mạnh vượt trội:** Tổng tài sản vượt **`1.318 triệu tỷ VND`** (+10.6% YTD), VCSH CĐ mẹ đạt **`187.1 nghìn tỷ VND`**. **`NPL = 1.27%`** vẫn rất thấp so với ngành, trong khi **`LLR = 107.10%`** (ngân hàng duy nhất trong nhóm Bank Core giữ bao phủ >100%) và **`Credit Cost = 0.41%`** (giảm liên tục từ `0.84%` năm 2023). **`CAR` FY2025 đạt `14.61%`** — bộ đệm vốn cực dày để duy trì tăng trưởng tín dụng ~20%/năm.
- **Điểm cần theo dõi (Watch-item):**
  1. **`LDR` thuần (Dư nợ / Tiền gửi KH) ở mức `131.31%`** (từ `124.03%` cuối 2025) khi tín dụng 9T/2026 tăng **+13.1% YTD** nhanh hơn tiền gửi KH (**+6.9% YTD**), buộc ngân hàng bổ sung nguồn vốn từ giấy tờ có giá/trái phiếu và thị trường liên ngân hàng.
  2. **`NPL` nhích nhẹ từ `1.08%` (Q2) lên `1.27%` (Q3/2026)**, kéo `LLR` giảm từ `125.64%` xuống `107.10%` — cần theo dõi liệu nợ xấu hệ sinh thái BĐS/XD có tiếp tục tăng trong Q4/2026.
- **Lưu ý phương pháp:** Không áp dụng `D/E`, `EV/EBITDA`, hay `FCF` cho báo cáo ngân hàng `TCB`.

### 2.4. Định giá (`P/B` vs `ROE`, ex-MI), Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares` = `28,639.6 tỷ / 10,629.36M` = **`2,694 VND`** → **`P/E (ex-MI) = 7.70x`** (Vietcap `7.79x`).
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares` = `(197,324.6 - 10,237.7) tỷ / 10,629.36M` = **`17,601 VND`** → **`P/B (ex-MI) = 1.18x`** (Vietcap `1.19x`).
  - **Lưu ý trọng yếu về Lợi ích CĐTS (`MI`):** `bsa210` tăng vọt từ `2,520.5 tỷ` (FY2024, `1.70%` VCSH) lên **`9,456.9 tỷ` (FY2025)** và **`10,237.7 tỷ` (Q3/2026, `5.19%` VCSH)** — phản ánh hoạt động tăng vốn/niêm yết công ty con trong hệ sinh thái chứng khoán (`TCBS`). Việc loại trừ `MI` là bắt buộc để tránh định giá rẻ ảo (~`1.12x` nếu dùng VCSH hợp nhất).
- **Định giá lịch sử (Vietcap `statistics`):**
  - `P/B`: FY2021–2025 dao động **`0.67x – 1.70x`** (FY2021 `0.98x`, FY2022 `1.00x`, FY2023 `0.67x`, FY2024 `1.70x`, FY2025 `0.88x`).
  - `P/E`: FY2021–2025 dao động **`4.82x – 11.48x`** (FY2021 `5.04x`, FY2022 `5.56x`, FY2023 `4.82x`, FY2024 `11.48x`, FY2025 `5.89x`).
  - **Nhận định `P/B` vs `ROE`:** Với `ROE = 15.22%` nhưng bộ đệm vốn rất dày (`CAR = 14.61%`, `LLR = 107.1%`) và `ROA = 2.30%` đầu ngành, mức **`P/B (ex-MI) = 1.18x`** nằm ở vùng **hấp dẫn để tích lũy dài hạn** — nhất là khi tăng trưởng LNST 9T/2026 đang tăng tốc (+23.7% YoY riêng Q3).
- **Chính sách cổ tức & sự kiện vốn (`corporate_events`):**
  - **`2026-10-29`:** Trả cổ tức bằng cổ phiếu tỷ lệ **50.0%** *(GDKHQ — tác động làm giá tham chiếu giảm ~1/3, cần điều chỉnh khi đọc MA50–200 và Volume Profile 120D/250D)*.
  - **`2026-05-19`:** Cổ tức tiền mặt FY2025 **700 VND/CP** (trước đó `2025-09-30` chia tiền mặt FY2024 **1,000 VND/CP**, `2024-05-21` chia **1,500 VND/CP**).
  - **`2024-06-20`:** Cổ phiếu thưởng tỷ lệ **100.0%**; cùng các đợt ESOP nhỏ `~0.3%/năm` (`2024-11-30`, `2025-08-04`).
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **64 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **303.57 triệu CP** (~**6,523.1 tỷ VND**), tỷ trọng TB **5.21%** (cao nhất **12.54%**) — mức độ đồng thuận tổ chức **cao hàng đầu thị trường**.
  - Danh sách tiêu biểu: `VEIL`, `FUEVFVND`, `E1VFVN30`, `DCDS`, `VINACAPITAL-VEOF`, `VINACAPITAL-VMEEF`, `VCBF-BCF`, `K-VIETNAM`, `BVFED`, `VLGF`, `SSI-SCA`.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `TCB` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **19,450** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (chưa ĐC) | 20,858 / 25,053 / 28,282 / 30,097 | 1,667 / 1,706 / 1,741 / 1,771 | *Lưu ý: `MA50–MA200` chưa ĐC bị nhiễu bởi chia CP 50% `2026-10-29`* |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 20,732 / 21,420 / 21,289 / 21,133 | 1,659 / 1,700 / 1,740 / 1,768 | Giá bám sát cụm `MA20–MA200` đã điều chỉnh (`~20.9–21.5k`) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 24,943 / 18,512 | 1,933 / 1,586 | Drawdown **-22.02%** từ đỉnh 52W, cách đáy 52W **+5.07%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **63.75** | 59.37 | Động lượng ngắn hạn tích cực, khỏe hơn VNINDEX |
| `ATR(14)` / Biến động 1 năm | **496 VND (2.39%)** / **30.37%** | 23 pts (1.41%) / 19.61% | Biên độ dao động thu hẹp sau chia tách |
| Lợi suất `1W` / `1M` / `3M` | -1.43% / **-2.58%** / **-4.68%** | -0.86% / -4.57% / -9.06% | **Vượt trội VNINDEX ở 1M (+1.99%) và 3M (+4.38%)** |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | -5.59% / -14.65% / -9.74% / +106.74% | -12.88% / -9.29% / -3.60% / +45.28% | **Phòng thủ tốt nhất nhóm Bank Core 6M (+7.19% vs VNI)**, 3Y vượt trội (+69.9%) |
| Dòng tiền khối ngoại **`20D` / `60D`** / `1Y` | **+380.08 / +292.14** / -3,376.18 tỷ | -14,462 / -44,341 / -135,231 tỷ | **Điểm sáng lớn: ngoại quay lại mua ròng mạnh 20D/60D** |

### 3.2. Bản đồ Volume Profile (tính trực tiếp từ `market_prices_daily`, 20 mức giá)

*Lưu ý quan trọng: `TCB` chốt quyền cổ tức CP 50% ngày **`2026-10-29`**, do đó dữ liệu OHLCV gốc tạo **2 cụm thanh khoản tách biệt** (lưỡng đỉnh do chia tách): vùng **`30,780 – 34,490`** là giá **trước chia** (quy đổi `÷ 1.5` ≈ **`20,520 – 22,993 VND`** sau chia).*

| Khung nhìn | `POC` (tâm vùng KL lớn nhất) | Top cụm `HVN` chính (% KL giao dịch) | Ý nghĩa cung–cầu (quy đổi sau chia 50%) |
| :--- | :---: | :--- | :--- |
| **60 phiên** | **21,628 – 21,773** (14.08%) | 21,047–21,192 (10.86%); 21,773–21,918 (9.10%); 21,337–21,483 (8.99%) | Vùng cân bằng chính **sau chia** là **`20,400 – 21,900`** (~39.4% KL 60D) |
| **120 phiên** | **21,618 – 21,823** (13.73%) | 21,001–21,207 (10.34%); 21,412–21,618 (9.50%); 21,207–21,412 (9.01%) | Vùng cung trước chia quy đổi **`20,900 – 22,400`** trùng khớp nền hiện tại |
| **250 phiên (1Y)** | **20,923 – 21,191** (10.93%) | 21,191–21,459 (10.31%); 21,727–21,995 (9.74%); 21,459–21,727 (8.84%) | Nền giá vốn lớn nhất 1 năm quy đổi quanh **`20,500 – 23,000`** |
| **500 phiên (2Y)** | **21,467 – 22,129** (15.93%) | 22,129–22,791 (13.97%); 20,805–21,467 (10.05%) | Vùng cân bằng lõi 2 năm rất chặt tại **20,805–22,791** (~40.0% KL) |

*\*Vùng giá gốc trước ngày GDKHQ `2026-10-29` (chia 1.5 để quy đổi tương đương thị giá hiện tại).*

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-03` → `2026-12-21`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (tr CP) | GTGD (tỷ) | Khối ngoại ròng (tỷ) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `2026-12-03` | 21,000 | 21,300 | 20,750 | 21,000 | 18.10 | 303.06 | **+37.15** |
| `2026-12-04` | 21,000 | 21,500 | 21,000 | **21,400** | 15.89 | 307.29 | **+94.67** |
| `2026-12-07` | 21,100 | 21,350 | 21,000 | 21,100 | 29.98 | 185.27 | **+32.17** |
| `2026-12-08` | 21,000 | 21,200 | 20,850 | 20,850 | 11.33 | 146.66 | **+18.92** |
| `2026-12-09` | 20,750 | 21,150 | 20,600 | 21,050 | 13.84 | 202.68 | **+19.17** |
| `2026-12-10` | 20,900 | 21,200 | 20,900 | 21,050 | 6.53 | 122.94 | **+30.25** |
| `2026-12-11` | 20,800 | 21,150 | 20,700 | 21,000 | 5.19 | 108.09 | **+27.20** |
| `2026-12-14` | 21,100 | 21,100 | 20,800 | 21,000 | 13.99 | 159.87 | -4.60 |
| `2026-12-15` | 20,900 | 21,050 | 20,800 | 21,000 | 13.71 | 162.50 | **+6.47** |
| `2026-12-21` | 20,850 | 20,950 | 20,700 | **20,750** | 8.30 | *N/A* | *N/A* |

- **VSA & Dòng tiền:** Giá tích lũy nén biên cực chặt **`20,600 – 21,500`** suốt 10 phiên. Phiên `12-04` bứt lên `21,400` kèm ngoại mua ròng **`+94.67 tỷ`**; các nhịp test lại `20,600–20,700` (`12-09`, `12-11`, `12-16`) đều có cầu đỡ và thanh khoản thấp dần (`5.19–8.30 triệu CP` ở nửa cuối giai đoạn). **Khối ngoại mua ròng 8/9 phiên có số liệu (tổng `+261.40 tỷ VND`)** — hành vi gom ròng rất nhất quán của tổ chức. *(Lưu ý: GTGD/Ngoại ròng phiên `2026-12-21` đang để trống trên bản ghi Supabase).*

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`19,650 – 20,750`** (đáy sau chia `19,650`, HVN 60D `20,388–21,125`).
- **Vùng kháng cự ngắn / Điểm kích hoạt xu hướng:** **`21,125 – 21,900`** (`POC 60D` + cụm `MA50–MA200` đã điều chỉnh `21.15–21.51k`). Vượt **`21,900`** kèm `KL > 18–20 triệu CP` xác nhận thoát nền tích lũy sau chia.
- **Mục tiêu trung hạn (Target):** **`22,400 – 23,000`** (cận trên vùng cung 120D/250D quy đổi sau chia).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`19,650`** kèm thanh khoản bán tăng mạnh (>20 triệu CP).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) Độ tập trung cao vào hệ sinh thái BĐS/XD/TPDN theo đặc thù mô hình kinh doanh TCB (nhạy cảm nếu `NPL` tăng tiếp từ `1.27%`); (ii) `ROE` (`15.22%`) thấp hơn `MBB`/`HDB` do nền vốn dày (`CAR = 14.61%`) và `MI` tăng lên `5.19%` VCSH; (iii) `LDR` thuần ở mức `131.31%` và `CASA` giảm về `32.53%` có thể gây áp lực nhẹ lên `COF`.
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN ƯU TIÊN CAO TRONG RỔ CORE (`10%` sleeve Core / `4%` toàn quỹ)**. Sự kết hợp giữa **chất lượng tài sản số 1 (`LLR 107.1%`, `Credit Cost 0.41%`, `ROA 2.30%`)**, **lợi nhuận Q3 tăng tốc +23.7% YoY**, **định giá `P/B ex-MI = 1.18x`** và **dòng tiền ngoại mua ròng mạnh** ủng hộ chiến lược **nắm giữ và tái cân bằng kỷ luật theo `CORE_DIAMOND10_HPG_EW`**.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/B (ex-MI) ~ 1.18x`, `P/E (ex-MI) ~ 7.70x` (giá `20,750`) | **Active (`CORE`)** | Mở rộng đầy đủ FY2021–Q3/2026 chuẩn `ACB.md`; lưu ý hiệu ứng chia CP 50% `2026-10-29` và `MI = 5.19%`; chờ Q4/2026 & `CAR` FY2026 |
