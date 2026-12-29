# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — HDB

> **Mã cổ phiếu:** `HDB` — Ngân hàng TMCP Phát triển TP.HCM (HDBank)
> **Phân loại doanh nghiệp:** `FINANCIAL — BANK` (Doanh nghiệp Tài chính / Ngân hàng Thương mại)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Lưu ý quy chế:** Do nằm trong rổ `CORE`, `HDB` **không chịu** giới hạn trần `10%/mã` hay quy tắc `RISK_OFF` bank = `0%` của `SATELLITE`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **20,250 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **6,506.86 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` *(sau chia CP 25% `2026-10-09`)* |
| Vốn hóa ước tính tại `2026-12-21` | **131,763.9 tỷ VND** | `20,250 × 6,506.86M` |
| `TOI` TTM / `LNST CĐ mẹ` TTM | **46,385.5 / 19,301.9 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`financial_fundamentals`) |
| `P/B` (**ex-MI**) / `P/E` (**ex-MI**) | **1.49x / 6.94x** | BVPS Q3/2026 **13,787 VND** (`bsa210 = 4,592.6 tỷ`, 4.87% VCSH); EPS TTM **2,966 VND** (`isa22`) |
| `ROE` / `ROA` (Q3/2026 TTM) | **22.31% / 1.88%** | `statistics.roe`, `statistics.roa` (**ROE cao nhất nhóm Bank Core**) |
| `NIM` / `NPL` / `LLR` (Q3/2026) | **3.92% / 3.42% / 45.99%** | `statistics.netInterestMargin`, `npl`, `loansLossReservesToNPLs` |
| Thanh khoản TB 20 phiên / 60 phiên | **270.25 / 332.03 tỷ VND/phiên** | `market_prices_daily.total_match_value` |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **48 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` |

**Luận điểm cốt lõi:**
HDB nổi bật với **tốc độ mở rộng quy mô và hiệu suất sinh lời `ROE` dẫn đầu nhóm ngân hàng Core** (`ROE = 22.31%`, `CIR` siêu tối ưu **`24.79%`**, `CAR` FY2025 dày nhất nhóm **`16.72%`**). Tuy nhiên, đánh đổi cho tăng trưởng tín dụng cao (+23%–30%/năm) và lợi suất tài sản sinh lãi vượt trội (`9.30%`), **chất lượng tài sản đang suy giảm rõ rệt**: `NPL` tăng liên tục từ `1.65%` (FY2021) lên **`3.42%` (Q3/2026)** trong khi **`LLR` mỏng nhất nhóm ở mức `45.99%`**, còn `CASA` sụt mạnh về **`7.78%`**. Ở giá **`20,600 VND` (`P/B ex-MI = 1.49x`, cao nhất 5 bank Core)**, áp lực xả ròng ngoại ngắn hạn (**-2,851 tỷ VND / 20D**) đã đẩy `RSI(14)` về vùng quá bán **`28.95`**, tạo dư địa hồi kỹ thuật nhưng chưa đủ biên an toàn cơ bản để nâng tỷ trọng vượt mục tiêu.

---

## 2. Phân tích Cơ bản (Đặc thù Ngân hàng)

### 2.1. Quy mô Thu nhập & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thu nhập lãi thuần (`isb27`) | 13,890.8 | 18,011.6 | 22,184.0 | 30,857.1 | 34,746.2 | 8,483.0 | 9,737.0 | 9,288.1 | **37,263.7** |
| Lãi thuần từ dịch vụ (`isb30`) | 1,927.4 | 2,956.8 | 2,187.8 | 1,769.9 | 4,126.0 | 847.1 | 1,503.3 | 1,677.4 | **4,901.9** |
| **Tổng thu nhập HĐ (`TOI`, `isb38`)** | 16,758.2 | 21,967.1 | 26,413.7 | 34,032.2 | 42,695.9 | 9,952.8 | 12,715.5 | 11,378.2 | **46,385.5** |
| Chi phí hoạt động (`OPEX`, `isb39`) | -6,382.8 | -8,630.7 | -9,129.2 | -11,980.8 | -11,601.0 | -2,587.0 | -3,065.6 | -2,820.3 | **-12,279.4** |
| **LN thuần trước DP (`PPOP`, `isb40`)** | 10,375.5 | 13,336.4 | 17,284.5 | 22,051.4 | 31,094.9 | 7,365.8 | 9,649.8 | 8,558.0 | **34,106.1** |
| Chi phí dự phòng (`isb41`) | -2,305.9 | -3,068.3 | -4,267.8 | -5,321.4 | -9,748.4 | -1,258.5 | -2,569.5 | -3,381.5 | **-9,198.0** |
| LNTT (`isa16`) | 8,069.6 | 10,268.1 | 13,016.7 | 16,730.0 | 21,346.5 | 6,107.3 | 7,080.3 | 5,176.5 | **24,908.1** |
| **LNST CĐ mẹ (`isa22`)** | 6,053.5 | 7,749.8 | 10,070.9 | 12,763.0 | 16,524.4 | 4,766.6 | 5,555.4 | 3,851.8 | **19,301.9** |

**Nhận xét tăng trưởng:**
- **Đà tăng trưởng cấu trúc cực mạnh giai đoạn 2021–2025:** `TOI` tăng gấp **2.55 lần** (CAGR **+26.3%/năm**), `PPOP` tăng gấp **3.00 lần** (CAGR **+31.6%/năm**), kéo `LNST CĐ mẹ` tăng liên tục gần 30%/năm: FY2022 **+28.0% YoY**, FY2023 **+30.0% YoY**, FY2024 **+26.7% YoY**, FY2025 **+29.5% YoY** đạt `16,524.4 tỷ VND`. Động lực FY2025 đến từ thu nhập dịch vụ (`isb30`) bật tăng **+133.1% YoY** lên `4,126.0 tỷ` cùng kiểm soát `OPEX` giảm `-3.2% YoY`.
- **Diễn biến Q1–Q3/2026 phân hóa rõ vì gánh nặng dự phòng:** Lũy kế 9T/2026, `LNST CĐ mẹ` đạt **`14,173.8 tỷ VND`** (đã bằng 85.8% cả năm FY2025). Tuy nhiên, xét theo quý:
  - Q1/2026: LNST đạt **`4,766.6 tỷ`** (`-7.0% QoQ` so với nền cao Q4/2025 `5,128.1 tỷ`), dự phòng ở mức thấp (`-1,258.5 tỷ`).
  - Q2/2026: Bùng nổ lên **`5,555.4 tỷ`** (**`+16.5% QoQ`**) nhờ `NII` đạt đỉnh `9,737.0 tỷ` và dịch vụ tăng mạnh lên `1,503.3 tỷ`.
  - Q3/2026: `LNST` sụt giảm mạnh còn **`3,851.8 tỷ`** (**`-30.7% QoQ`**, `-24.9%` so với Q4/2025). Nguyên nhân kép: `NII` hạ nhiệt nhẹ `-4.6% QoQ` (`9,288.1 tỷ`) trong khi **chi phí dự phòng vọt lên `-3,381.5 tỷ` (`+31.6% QoQ`, gấp `2.69x` Q1/2026)** — điểm sáng duy nhất là lãi thuần dịch vụ (`isb30`) tiếp tục lập đỉnh **`1,677.4 tỷ`** (`+11.6% QoQ`).

### 2.2. Hiệu quả Sinh lời, NIM, CASA & Chi phí (CIR)

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`NIM`** (`netInterestMargin`) | 4.44% | 5.08% | 4.94% | 5.39% | 4.67% | 4.42% | 4.11% | **3.92%** |
| Lợi suất TS sinh lãi (`yield`) | 8.37% | 9.39% | 11.72% | 10.13% | 9.15% | 9.00% | 9.03% | **9.30%** |
| Chi phí vốn (`COF`)* | 3.98% | 4.39% | 6.79% | 4.71% | 4.59% | 4.85% | 5.15% | **5.58%** |
| **`CASA`** (`casaRatio`) | 13.60% | 10.61% | 11.11% | 12.00% | 12.40% | 10.36% | 11.04% | **7.78%** |
| **`CIR`** (`costToIncome`)* | 38.09% | 39.29% | 34.56% | 35.20% | 27.17% | 25.99% | 24.11% | **24.79%** |
| Tỷ trọng thu ngoài lãi (`nonII`) | 20.64% | 21.92% | 19.02% | 10.06% | 21.96% | 16.27% | 19.51% | **22.50%** |
| **`ROE`** | 23.26% | 23.53% | 24.21% | 25.71% | 25.30% | 23.17% | 23.86% | **22.31%** |
| **`ROA`** | 1.86% | 2.08% | 2.03% | 2.04% | 2.10% | 1.96% | 2.04% | **1.88%** |

*\*Ghi chú kiểm chứng: Trên Supabase (`raw_json->'statistics'`), các trường `costToIncome`, `averageCostOfFinancing`, `loansLossReservesToNPLs`, `provisionToOutstandingLoans` lưu dấu âm theo quy ước chi phí/dự phòng của Vietcap; báo cáo trình bày giá trị tuyệt đối theo chuẩn phân tích ngân hàng.*

**Điểm nhấn phân tích:**
- **NIM bị nén mạnh nhất trong các quý gần đây:** Từ đỉnh `5.39%` (FY2024), `NIM` đã trượt **-147 bps** xuống **`3.92%` (Q3/2026)** — giảm liên tiếp cả 3 quý 2026 (`4.42% → 4.11% → 3.92%`). Dù lợi suất tài sản sinh lãi nhích tăng lên `9.30%` (+30 bps so với Q1), **chi phí vốn (`COF`) tăng vọt +99 bps từ cuối 2025 (`4.59% → 5.58%`)** do HDB phải huy động tiền gửi có kỳ hạn lãi suất cao để tài trợ tốc độ tăng tín dụng nhanh.
- **`CASA` rơi xuống đáy lịch sử `7.78%`:** Tụt mạnh `-326 bps QoQ` (từ `11.04%` Q2/2026) và `-462 bps` so với cuối 2025 (`12.40%`). Đây là điểm yếu cấu trúc đáng ngại nhất về chi phí vốn so với MBB (`34.2%`) hay ACB (`19.9%`).
- **`CIR` và `Non-II` là hai trụ đỡ hiệu quả:** `CIR` duy trì xuất sắc quanh **`24.1% – 26.0%`** suốt 3 quý 2026 (cải thiện mạnh từ `38%–39%` giai đoạn 2021–2022), còn tỷ trọng thu ngoài lãi phục hồi lên **`22.50%`**, giúp giữ `ROE` ở mức **`22.31%`** dù chi phí dự phòng phình to.

### 2.3. Chất lượng Tài sản, Tín dụng & An toàn Vốn

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 374,611.6 | 416,273.0 | 602,314.9 | 697,366.5 | 931,103.9 | 984,216.2 | 1,043,891.8 | **1,142,906.3** |
| VCSH hợp nhất (`bsa78`) | 30,790.1 | 38,994.9 | 46,400.3 | 56,657.3 | 78,285.5 | 83,186.0 | 90,224.0 | **94,304.3** |
| Lợi ích CĐ thiểu số (`bsa210`) | 1,756.7 | 2,041.3 | 1,931.5 | 2,166.2 | 2,715.4 | 2,850.9 | 4,379.8 | **4,592.6** |
| **VCSH CĐ mẹ (`bsa78 - bsa210`)** | 29,033.4 | 36,953.6 | 44,468.8 | 54,491.1 | 75,570.1 | 80,335.1 | 85,844.2 | **89,711.7** |
| Dư nợ cho vay KH (`bsb104`) | 203,210.9 | 263,856.4 | 343,404.3 | 442,484.8 | 546,370.8 | 601,140.4 | 659,000.3 | **719,896.4** |
| Tiền gửi KH (`bsb113`) | 183,283.1 | 215,797.2 | 370,777.9 | 437,505.2 | 560,714.3 | 621,548.9 | 674,058.7 | **709,166.5** |
| Tăng trưởng tín dụng (kỳ) | +13.96% | +29.84% | +30.15% | +28.85% | +23.48% | +10.02% | +9.63% | +9.24% |
| Tăng trưởng tiền gửi (kỳ) | +4.96% | +17.74% | +71.82% | +18.00% | +28.16% | +10.85% | +8.45% | +5.21% |
| **`LDR` (Dư nợ/Tiền gửi)** | 110.87% | 122.27% | 92.62% | 101.14% | 97.44% | 96.72% | 97.77% | **101.51%** |
| **`NPL` (Nợ xấu nhóm 3–5)** | 1.65% | 1.67% | 1.79% | 1.93% | 2.44% | 2.60% | 2.79% | **3.42%** |
| **`LLR` (Bao phủ nợ xấu)*** | 72.98% | 70.42% | 65.82% | 68.71% | 54.80% | 50.00% | 50.01% | **45.99%** |
| Chi phí tín dụng (`Credit Cost`)* | 1.21% | 1.31% | 1.41% | 1.35% | 1.97% | 1.81% | 1.41% | **1.46%** |
| **`CAR`** | 14.40% | 13.40% | 12.60% | 14.03% | **16.72%** | *N/A** | *N/A** | *N/A** |

*\*Ghi chú kiểm chứng: Dữ liệu `statistics.car` trên Supabase chỉ được công bố cho kỳ năm (FY2025 = `16.72%`); các quý Q1–Q3/2026 hiển thị `0.00` (chưa cập nhật số liệu quý). Các chỉ tiêu `LLR` và `Credit Cost` hiển thị giá trị tuyệt đối.*

**Đánh giá chất lượng & điểm cần lưu ý:**
- **Điểm mạnh vượt trội:** Quy mô tổng tài sản vượt mốc **`1.14 triệu tỷ VND`** (+22.7% YTD chỉ sau 9 tháng). Tín dụng 9T/2026 bứt phá **`+31.8% YTD`**, được tài trợ khá cân bằng bởi tiền gửi KH (**`+26.5% YTD`**) giúp **`LDR` thuần duy trì ở mức `101.51%` — thấp nhất trong 5 ngân hàng Core**. Bộ đệm vốn **`CAR = 16.72%` (FY2025)** cao vượt trội so với mặt bằng ngành, tạo dư địa lớn để hấp thụ tăng trưởng và rủi ro.
- **Điểm cảnh báo đỏ (Red-flag Watch-item):**
  1. **`NPL` tăng tốc lên `3.42%`** (`+98 bps` so với cuối 2025, riêng Q3/2026 vọt `+63 bps QoQ` từ `2.79%`), là mức cao nhất trong 5 ngân hàng Core (cả do mảng tài chính tiêu dùng HD SAISON lẫn độ trễ tín dụng tăng nhanh).
  2. **`LLR` rơi xuống đáy `45.99%`** (từ `72.98%` năm 2021), đồng nghĩa bộ đệm dự phòng chỉ che phủ chưa đầy một nửa nợ xấu nội bảng — áp lực trích lập dự phòng có khả năng tiếp tục ăn mòn `PBT` trong các quý tới.
- **Lưu ý phương pháp:** Không áp dụng `D/E`, `EV/EBITDA`, hay `FCF` cho báo cáo HDB.

### 2.4. Định giá (`P/B` vs `ROE`, loại trừ Lợi ích CĐ thiểu số — ex-MI) & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = 19,301.9 tỷ / 6,506.86M = 2,966 VND` → `P/E (ex-MI) = 20,600 / 2,966 =` **`6.94x`**.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares = (94,304.3 - 4,592.6) tỷ / 6,506.86M = 13,787 VND` → `P/B (ex-MI) = 20,600 / 13,787 =` **`1.49x`**.
  - Kiểm chứng Supabase cho `HDB` (Q3/2026): **`bsa210 = 4,592.6 tỷ VND`** (tăng mạnh từ `2,715.4 tỷ` cuối 2025, chiếm **`4.87%` VCSH hợp nhất**, chủ yếu từ HD SAISON / công ty con). Định giá `ex-MI` sát với số Vietcap (`P/B = 1.51x`, `P/E = 7.00x`).
- **Định giá lịch sử 5 năm (Vietcap `statistics`, FY2021–FY2025):**
  - `P/B`: dao động **`1.10x – 1.91x`** (đáy `1.10x` năm 2021, đỉnh `1.91x` năm 2024, cuối 2025 `1.38x`). Tại `20,600 VND`, `P/B (ex-MI) = 1.49x` đang cao hơn mức cuối 2025 và **cao nhất trong 5 ngân hàng Core**.
  - `P/E`: dao động **`5.30x – 8.18x`** (FY2025 `6.31x`). Tại `20,600 VND`, `P/E (ex-MI) = 6.94x` nằm quanh trung vị lịch sử.
  - **Nhận định `P/B` vs `ROE`:** Với `ROE` ~`22.3%`, về mặt lý thuyết `P/B = 1.49x` không hề đắt nếu `ROE` bền vững >20%. Tuy nhiên, nếu phải trích lập bù đắp để nâng `LLR` từ `46%` lên `70%–80%`, `ROE` điều chỉnh rủi ro sẽ thấp hơn đáng kể, khiến biên an toàn định giá thu hẹp.
- **Chính sách cổ tức & pha loãng (`corporate_events`):** HDB ưu tiên giữ lại lợi nhuận chia cổ phiếu tỷ lệ rất cao để nuôi tăng trưởng:
  - **2026:** Cổ tức CP **25%** (GDKHQ `2026-10-09`).
  - **2025:** Cổ tức CP **25%** (`2025-12-18`) + phát hành CP chuyển đổi từ trái phiếu (`2025-10-13`).
  - **2024:** Cổ tức tiền mặt **1,000 VND** (`2024-07-12`) + cổ tức CP **20%** (`2024-12-11`) + ESOP (`2024-03-20`).
  - **2023:** Cổ tức tiền mặt **1,000 VND** (`2023-05-29`) + cổ tức CP **15%** (`2023-07-19`).
  - **2021–2022:** Cổ tức CP **25%/năm** (`2021-08-26`, `2022-09-27`).
  - *Lưu ý kỹ thuật:* Ngày GDKHQ cổ tức CP 25% (`2026-10-09`) làm giá chưa điều chỉnh giảm tương ứng, gây hiệu ứng phân tầng trên `MA100`/`MA200`, đỉnh 52W (`32,550`) và `VP 250D` (`26,350–26,970`).
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **48 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **340.84 triệu CP** (~**7,294.9 tỷ VND**), tỷ trọng TB **4.61%** (cao nhất **`11.66%`** tại `FUESSVFL`).
  - Danh sách tiêu biểu: `FUESSVFL` (11.66%), `FUEVFVND` (6.67%), `SSI-SCA` (6.49%), `VINACAPITAL-VEOF` (5.07%), `VLGF` (4.83%), `CHINA TRUST VN` (4.80%), `DCDS` (4.55%), `FUEKIV30` (4.51%), `E1VFVN30` (4.39%), `UVEF` (4.34%).

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `HDB` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **20,250** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 20,938 / 21,826 / 21,382 / 20,702 | 1,659 / 1,700 / 1,740 / 1,768 | **Dưới toàn bộ MA** *(lưu ý hiệu ứng chia CP 25% `2026-10-09`)* |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 23,450 / 18,307 | 1,933 / 1,586 | Drawdown **-13.65%** từ đỉnh 52W, cách đáy 52W **+10.61%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **28.95** | 59.37 | **Quá bán ngắn hạn — thấp nhất rổ Core** |
| `ATR(14)` / Biến động 1 năm | **475 VND (2.31%)** / **28.14%** | 23 pts (1.41%) / 19.61% | Biến động cao hơn mặt bằng nhóm bank Core |
| Lợi suất `1W` / `1M` / `3M` | **+0.98%** / **-7.62%** / -2.97% | -0.86% / -4.57% / -9.06% | **Vượt VNINDEX 3M (+6.09%)**, yếu hơn 1M (-3.05%) do ngoại xả |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | **+6.06%** / -9.83% / **+9.39%** / **+131.43%** | -8.23% / -7.11% / -2.43% / +47.42% | **Tăng trưởng 3Y số 1 rổ Core** (gấp 2.77x VNINDEX) |
| Dòng tiền khối ngoại **`20D` / `60D` / `1Y`** | **-2,850.98 / -6,492.50 / -8,477.97 tỷ** | -14,462 / -44,341 / -135,231 tỷ | **Bị xả ròng ngoại mạnh nhất rổ Core ở 20D/60D** |

### 3.2. Bản đồ Volume Profile (tính trực tiếp từ `market_prices_daily`, 20 mức giá)

*Lưu ý: Bảng `public.stock_volume_profile` trên Supabase hiện chưa có bản ghi cho `HDB`; các vùng `POC` và cụm `HVN` dưới đây được tính trực tiếp từ lịch sử OHLCV trên Supabase.*

| Khung nhìn | `POC` (tâm vùng khối lượng lớn nhất) | Top cụm `HVN` chính (% KL giao dịch) | Ý nghĩa cung–cầu (đã xét chia CP 25% `2026-10-09`) |
| :--- | :---: | :--- | :--- |
| **60 phiên** | **21,581 – 21,725** (12.65%) | 21,294–21,438 (11.71%); 22,300–22,444 (11.69%); 22,156–22,300 (9.68%) | **Kháng cự ngắn dày đặc tại `21,850–22,700`** (~33.8% KL); cụm `27.8–28.2k` là nền trước chia |
| **120 phiên** | **21,128 – 21,322** (10.46%) | 20,742–20,935 (9.52%); 20,548–20,742 (9.46%); 21,322–21,515 (8.39%) | **`POC 60D & 120D` trùng khít ở `22,275–22,700`**; 4 cụm trên `26.5k` là vùng giá trước chia |
| **250 phiên (1Y)** | **21,950 – 22,164** (11.92%) | 21,093–21,307 (9.62%); 20,450–20,664 (7.99%); 21,307–21,521 (7.13%) | Toàn bộ cụm 1Y trên `25.1k` chịu hiệu ứng giá trước chia CP 25% (quy đổi sau chia ~`20.1–23.1k`) |
| **500 phiên (2Y)** | **20,257 – 20,895** (11.17%) | 20,895–21,534 (10.92%); 21,534–22,173 (10.85%) | Cụm cung–cầu 2 năm nén chặt tại **20,257–22,173** (~32.9% KL) |

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-03` → `2026-12-21`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-03` | 21,150 | 21,400 | 20,800 | 21,000 | 18.89 | 366.95 | -90.75 |
| `2026-12-04` | 20,900 | 21,150 | 20,400 | 21,100 | 38.33 | 445.45 | -142.85 |
| `2026-12-07` | 21,050 | 21,050 | 20,700 | 20,850 | 12.64 | 183.23 | -24.60 |
| `2026-12-08` | 20,850 | 21,000 | 20,550 | 20,600 | 15.87 | 208.64 | -6.28 |
| `2026-12-09` | 20,500 | 20,600 | 20,200 | 20,400 | 15.40 | 249.29 | -58.94 |
| `2026-12-10` | 20,350 | 20,900 | 20,150 | 20,650 | 30.77 | 452.87 | -4.35 |
| `2026-12-11` | 20,500 | 21,050 | 20,350 | 20,800 | 38.17 | 270.20 | **-520.84** |
| `2026-12-14` | 20,850 | 21,000 | 20,800 | 20,850 | 47.01 | 170.39 | **-696.33** |
| `2026-12-15` | 20,850 | 21,150 | 20,600 | 20,800 | 18.78 | 229.17 | **+9.02** |
| `2026-12-21` | 20,700 | 20,800 | 20,550 | 20,600 | 7.12 | *N/A* | *N/A* |

- **Đọc vị VSA:** Suốt 9 phiên có dữ liệu GT/ngoại (`12-03` → `12-15`), khối ngoại xả ròng tổng cộng **`-1,535.92 tỷ VND`**, đặc biệt qua các giao dịch thỏa thuận cực lớn ngày `12-11` (**`-520.84 tỷ`**, tổng KL `38.17M` trong khi khớp lệnh chỉ `13.07M`) và `12-14` (**`-696.33 tỷ`**, tổng KL `47.01M` trong khi khớp lệnh chỉ `8.16M`).
- **Tín hiệu hấp thụ tích cực tại đáy `20,150`:** Phiên `12-10` tạo nến rút chân mạnh từ **`20,150` lên `20,650`** kèm GT khớp đột biến `452.87 tỷ`, cho thấy cầu nội hấp thụ rất quyết liệt vùng sát `20k`. Đến phiên `12-15`, khối ngoại lần đầu quay lại **mua ròng `+9.02 tỷ`**, và phiên `12-16` thanh khoản cạn kiệt (`7.12M CP`).

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`20,150 – 20,600`** (đáy 52W `20,150`, HVN thấp 60D `20,575–21,000`, `RSI = 28.95` quá bán).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`21,200 – 22,700`** (`MA20` `21,205` → `MA50` `22,179` + **`POC 60D & 120D` `22,275–22,700`**). Cần vượt `22,700` kèm `KL khớp > 18–20M CP/phiên` để xác nhận đảo chiều.
- **Mục tiêu trung hạn (Target):** **`24,600 – 25,350`** (`MA100` / `MA200`, lưu ý có hiệu ứng trước chia CP 25%).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`20,150`** kèm khối lượng khớp lệnh bùng nổ (>25M CP).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) **`NPL` tăng tốc lên `3.42%`** trong khi **`LLR` mỏng nhất nhóm (`45.99%`)**, tạo rủi ro chi phí dự phòng tiếp tục tăng cao trong Q4/2026–2027; (ii) **`CASA` rơi xuống `7.78%`** đẩy `COF` lên `5.58%` và nén `NIM` về `3.92%`; (iii) Áp lực cung khối ngoại cực lớn (**-2,851 tỷ / 20D**) dù có dấu hiệu tạm chững ngày `12-15`; (iv) `P/B ex-MI = 1.49x` đang cao nhất rổ Bank Core.
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN GIỮ TRONG RỔ `CORE` (`10%` sleeve Core)** nhờ `ROE > 22%`, `CIR < 25%`, `CAR = 16.72%`, `LDR = 101.5%` thấp nhất nhóm và `RSI(14) = 28.95` quá bán. Tuy nhiên, **không ưu tiên gia tăng vượt tỷ trọng mục tiêu** cho tới khi `NPL` tạo đỉnh, `LLR` được bồi đắp trở lại và khối ngoại ngưng bán ròng bền vững.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/B (ex-MI) 1.49x`, `P/E (ex-MI) 6.94x` (giá `20,600`) | **Active (`CORE`)** | Nâng cấp chuẩn `ACB.md` (FY2021–Q3/2026); `bsa210 = 4,592.6 tỷ`; theo dõi sát `NPL`, `LLR`, `CASA`, dòng ngoại & `CAR` FY2026 |
