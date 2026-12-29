# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — ACB

> **Mã cổ phiếu:** `ACB` — Ngân hàng TMCP Á Châu (Asia Commercial Joint Stock Bank)
> **Phân loại doanh nghiệp:** `FINANCIAL — BANK` (Doanh nghiệp Tài chính / Ngân hàng Thương mại)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Lưu ý quy chế:** Do nằm trong rổ `CORE`, `ACB` **không chịu** giới hạn trần `10%/mã` hay quy tắc `RISK_OFF` bank = `0%` của `SATELLITE`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **19,250 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **5,804.42 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-21` | **111,735.1 tỷ VND** | `19,250 × 5,804.42M` |
| `TOI` TTM / `LNST` TTM | **36,151.7 / 16,096.4 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`financial_fundamentals`) |
| `P/B` (**ex-MI**) / `P/E` (**ex-MI**) | **1.10x / 7.10x** | BVPS Q3/2026 (~17,920 VND, `bsa210 = 0`); EPS TTM (~2,773 VND, `isa21 = 0`) |
| `ROE` / `ROA` (Q3/2026 TTM) | **16.23% / 1.52%** | `statistics.roe`, `statistics.roa` |
| `NIM` / `NPL` / `LLR` (Q3/2026) | **2.92% / 1.19% / 90.94%** | `statistics.netInterestMargin`, `npl`, `loansLossReservesToNPLs` |
| Thanh khoản TB 20 phiên / 60 phiên | **128.10 / 162.44 tỷ VND/phiên** | `market_prices_daily.total_match_value` |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **32 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` |

**Luận điểm cốt lõi:**
ACB vẫn là ngân hàng bán lẻ có **chất lượng tài sản hàng đầu hệ thống** (`NPL = 1.19%`, `CAR` FY2025 `12.45%`) và kỷ luật chi phí tốt (`CIR = 31.17%`). Tuy nhiên, áp lực nén **`NIM`** kéo dài (từ đỉnh `4.31%` năm 2022 xuống **`2.92%`** năm 2025–Q3/2026) cùng `LDR` tăng cao (`128.39%`) đã kéo `ROE` hạ từ `26.5%` về **`16.2%`**. Ở vùng giá **`19,700 VND` (`P/B ~ 1.10x`, sát đáy 52W `19,350`)**, phần lớn tin xấu về NIM và áp lực bán ròng cực lớn từ khối ngoại (**-8.550 tỷ VND trong 1 năm**) đã phản ánh đáng kể vào giá.

---

## 2. Phân tích Cơ bản (Đặc thù Ngân hàng)

### 2.1. Quy mô Thu nhập & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thu nhập lãi thuần (`isb27`) | 18,944.8 | 23,533.5 | 24,959.6 | 27,794.7 | 26,905.7 | 6,989.2 | 7,784.7 | 8,195.4 | **30,062.5** |
| Lãi thuần từ dịch vụ (`isb30`) | 2,894.0 | 3,526.2 | 2,922.3 | 3,238.8 | 3,146.7 | 992.9 | 825.4 | 791.2 | — |
| **Tổng thu nhập HĐ (`TOI`, `isb38`)** | 23,564.0 | 28,790.1 | 32,746.5 | 33,514.8 | 33,797.9 | 8,904.7 | 9,142.9 | 9,898.1 | **36,151.7** |
| Chi phí hoạt động (`OPEX`, `isb39`) | -8,229.8 | -11,605.0 | -10,874.3 | -10,902.6 | -10,924.4 | -2,850.5 | -2,715.8 | -3,084.9 | **-11,433.6** |
| **LN thuần trước DP (`PPOP`, `isb40`)** | 15,334.2 | 17,185.0 | 21,872.2 | 22,612.2 | 22,873.5 | 6,054.2 | 6,427.1 | 6,813.2 | **24,718.1** |
| Chi phí dự phòng (`isb41`) | -3,336.1 | -70.8 | -1,804.2 | -1,606.3 | -3,334.7 | -686.0 | -1,060.2 | -933.8 | **-4,636.7** |
| LNTT (`isa16`) | 11,998.1 | 17,114.2 | 20,068.0 | 21,005.9 | 19,538.8 | 5,368.1 | 5,366.9 | 5,879.4 | **20,081.4** |
| **LNST CĐ mẹ (`isa22`)** | 9,602.7 | 13,688.2 | 16,044.7 | 16,789.8 | 15,624.7 | 4,320.4 | 4,292.5 | 4,698.8 | **16,096.4** |

**Nhận xét tăng trưởng:**
- **Tín hiệu tạo đáy lợi nhuận từ đầu 2026:** Sau khi FY2025 giảm nhẹ (-6.9% YoY về 15,624.7 tỷ do NIM thu hẹp và trích lập dự phòng gấp đôi lên 3,334.7 tỷ), **9T/2026 đã lấy lại đà tăng trưởng tốt**:
  - Q1/2026: LNST **+17.5% YoY** (4,320.4 tỷ vs 3,678.3 tỷ).
  - Q2/2026: LNST **-12.1% YoY** (4,292.5 tỷ vs 4,881.2 tỷ — do nền Q2/2025 cao và tăng trích lập dự phòng).
  - Q3/2026: LNST tăng **+9.8% YoY** và **+9.5% QoQ** (4,698.8 tỷ), trong khi `NII` Q3/2026 đạt **8,195.4 tỷ** (+17.3% so với Q1/2026).

### 2.2. Hiệu quả Sinh lời, NIM, CASA & Chi phí (CIR)

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`NIM`** (`netInterestMargin`) | 4.09% | 4.31% | 3.89% | 3.61% | 2.92% | 2.87% | 2.89% | **2.92%** |
| Lợi suất TS sinh lãi (`yield`) | 7.28% | 7.45% | 8.16% | 6.61% | 6.38% | 6.53% | 6.90% | **7.33%** |
| Chi phí vốn (`COF`)* | — | 3.46% | 4.76% | 3.34% | 3.83% | 4.04% | 4.43% | **4.86%** |
| **`CASA`** (`casaRatio`) | 25.47% | 22.30% | 22.01% | 22.51% | 21.82% | 21.84% | 20.58% | **19.94%** |
| **`CIR`** (`costToIncome`)* | 34.93% | 40.31% | 33.21% | 32.53% | 32.32% | 32.01% | 29.70% | **31.17%** |
| Tỷ trọng thu ngoài lãi (`nonII`) | 24.28% | 22.08% | 30.90% | 20.45% | 25.17% | 27.05% | 16.89% | **20.25%** |
| **`ROE`** | 23.90% | 26.49% | 24.80% | 21.75% | 17.56% | 17.50% | 16.33% | **16.23%** |
| **`ROA`** | 1.98% | 2.41% | 2.42% | 2.12% | 1.65% | 1.65% | 1.54% | **1.52%** |

*\*Ghi chú kiểm chứng: Trên Supabase (`raw_json->'statistics'`), các trường `costToIncome`, `averageCostOfFinancing`, `loansLossReservesToNPLs`, `provisionToOutstandingLoans` lưu dấu âm theo quy ước chi phí/dự phòng của Vietcap; báo cáo trình bày giá trị tuyệt đối theo chuẩn phân tích ngân hàng.*

**Điểm nhấn phân tích:**
- **NIM đã bắt đầu đi ngang / nhích nhẹ tạo đáy** (`2.87%` Q1 → `2.89%` Q2 → `2.92%` Q3/2026) nhờ lợi suất tài sản sinh lãi tăng nhanh (+80 bps từ Q1 lên `7.33%`), bù đắp phần nào áp lực tăng chi phí vốn (`4.04% → 4.86%`).
- **`CASA` giảm về `19.94%`** (lần đầu dưới mốc 20% trong chuỗi 2021–2026), là điểm cần theo dõi chặt vì ảnh hưởng trực tiếp tới biên lãi trong môi trường lãi suất huy động đi lên.
- **`CIR` duy trì xuất sắc quanh `31%`**, tạo lớp đệm `PPOP` rất bền vững (24,718 tỷ TTM).

### 2.3. Chất lượng Tài sản, Tín dụng & An toàn Vốn

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 527,769.9 | 607,875.2 | 718,794.6 | 864,005.7 | 1,025,850.1 | 1,030,900.7 | 1,067,845.1 | **1,104,379.5** |
| VCSH hợp nhất (`bsa78`) | 44,900.9 | 58,438.7 | 70,956.0 | 83,461.7 | 94,519.7 | 98,751.1 | 99,314.5 | **104,013.1** |
| Lợi ích CĐ thiểu số (`bsa210`) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | **0.0** |
| **VCSH CĐ mẹ (`bsa78 - bsa210`)** | 44,900.9 | 58,438.7 | 70,956.0 | 83,461.7 | 94,519.7 | 98,751.1 | 99,314.5 | **104,013.1** |
| Dư nợ cho vay KH (`bsb104`) | 361,912.5 | 413,706.2 | 487,601.9 | 580,686.2 | 686,777.4 | 709,026.1 | 745,759.3 | **765,614.4** |
| Tiền gửi KH (`bsb113`) | 379,920.7 | 413,952.8 | 482,702.7 | 537,304.6 | 585,180.2 | 569,109.6 | 576,603.6 | **596,302.3** |
| Tăng trưởng tín dụng (kỳ) | +16.19% | +14.31% | +17.86% | +19.09% | +18.27% | +3.24% | +5.18% | +2.66% |
| Tăng trưởng tiền gửi (kỳ) | +7.57% | +8.96% | +16.61% | +11.31% | +8.91% | -2.75% | +1.32% | +3.42% |
| **`LDR` (Dư nợ/Tiền gửi)** | 95.26% | 99.94% | 101.01% | 108.07% | 117.36% | 124.59% | 129.34% | **128.39%** |
| **`NPL` (Nợ xấu nhóm 3–5)** | 0.77% | 0.74% | 1.21% | 1.49% | 0.97% | 0.97% | 1.03% | **1.19%** |
| **`LLR` (Bao phủ nợ xấu)** | 209.39% | 159.27% | 91.16% | 77.92% | 114.29% | 113.97% | 105.33% | **90.94%** |
| Chi phí tín dụng (`Credit Cost`) | 0.99% | 0.02% | 0.40% | 0.30% | 0.53% | 0.50% | 0.57% | **0.64%** |
| **`CAR`** | 11.23% | 12.80% | 12.50% | 11.80% | **12.45%** | *N/A** | *N/A** | *N/A** |

*\*Ghi chú kiểm chứng: Dữ liệu `statistics.car` trên Supabase chỉ được công bố cho kỳ năm (FY2025 = `12.45%`); các quý Q1–Q3/2026 hiển thị `0.00` (chưa cập nhật số liệu quý).*

**Đánh giá chất lượng & điểm cần lưu ý:**
- **Điểm mạnh:** Tổng tài sản vượt mốc **1.10 triệu tỷ VND**, vốn CSH vượt **104 nghìn tỷ VND**. `NPL` tăng nhẹ từ `0.97%` lên `1.19%` nhưng vẫn nằm trong nhóm thấp nhất toàn ngành.
- **Điểm cần theo dõi (Watch-item):**
  1. **`LDR` theo công thức thuần (Dư nợ / Tiền gửi KH) tăng lên `128.39%`** do tín dụng 3 quý đầu 2026 tăng **+11.5% YTD** trong khi tiền gửi KH mới tăng **+1.9% YTD** (ngân hàng phải bù đắp qua nguồn giấy tờ có giá / liên ngân hàng — đẩy `COF` lên `4.86%`).
  2. **`LLR` giảm về `90.94%`** (từ `114.29%` cuối 2025) khi nợ xấu nhích lên và dự phòng ở mức vừa phải (`Credit Cost = 0.64%`).
- **Lưu ý phương pháp:** Không áp dụng `D/E`, `EV/EBITDA`, hay `FCF` cho báo cáo ACB.

### 2.4. Định giá (`P/B` vs `ROE`, loại trừ Lợi ích CĐ thiểu số — ex-MI) & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares` → `P/E (ex-MI) = Giá / EPS_TTM (ex-MI)`.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares` → `P/B (ex-MI) = Giá / BVPS (ex-MI)`.
  - Kiểm chứng Supabase cho `ACB` (Q3/2026 & FY2025): **`bsa210 = 0.00` và `isa21 = 0.00`** (không có lợi ích CĐ không kiểm soát), nên `P/B (ex-MI) = 1.10x` và `P/E (ex-MI) = 7.10x` không đổi so với số hợp nhất.
- **Định giá lịch sử 5 năm (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (Q3/2026 Vietcap) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/B` | 1.32x | 1.38x | 1.41x | 1.28x | 1.08x | 1.29x | **1.11x** |
| `P/E` | 6.26x | 5.96x | 6.41x | 6.42x | 6.58x | 6.33x | **7.18x** |

  - Tại giá `19,700` (`2026-12-21`): `P/B (ex-MI)` ước tính ~**1.10x** (thấp hơn ~15% TB 5 năm `1.29x`, tiệm cận đáy cuối 2025); `P/E (ex-MI)` TTM ước tính ~**7.10x**.
  - **Nhận định `P/B` vs `ROE`:** Với `ROE` bền vững ~`16.2%` và chi phí vốn cổ phần giả định ~`12%–13%`, mức `P/B ~ 1.10x` đang ở vùng **chiết khấu hợp lý cho tích lũy dài hạn** (dù biên an toàn không rẻ đột biến nếu `ROE` tiếp tục trượt về <15%).
- **Chính sách cổ tức & sự kiện doanh nghiệp (`corporate_events`, từ 2021):**

| Ngày GDKHQ | Loại | Nội dung |
| :--- | :--- | :--- |
| `2026-06-15` | Cổ tức CP + tiền mặt | **13.0%** cổ phiếu + **700 VND/CP** (năm 2025) |
| `2025-05-23` | Cổ tức CP + tiền mặt | **15.0%** cổ phiếu + **1,000 VND/CP** (năm 2024) |
| `2024-05-31` | Cổ tức CP + tiền mặt | **15.0%** cổ phiếu + **1,000 VND/CP** (năm 2023) |
| `2023-06-01` | Cổ tức CP + tiền mặt | **15.0%** cổ phiếu + **1,000 VND/CP** (năm 2022) |
| `2022-06-02` | Cổ tức cổ phiếu | **25.0%** |
| `2021-06-10` | Cổ tức cổ phiếu | **25.0%** |

  *Lưu ý kỹ thuật:* GDKHQ `2026-06-15` (13% CP + 700 VND) tạo hiệu ứng chênh lệch giữa `VP 250D` trước chia (`22.5–24.0k`) và vùng giá hiện tại (`19.35–20.6k`).
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **32 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **193.29 triệu CP** (~**3,853.8 tỷ VND**), tỷ trọng TB **5.46%** (cao nhất **11.91%**).
  - Danh sách tiêu biểu: `VEIL`, `FUEVFVND`, `VINACAPITAL-VOF`, `VINACAPITAL-VMEEF`, `VCBF-BCF`, `VCBF-MGF`, `TCFIN`, `K-VIETNAM`, `BVFED`, `VLGF`.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `ACB` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **19,250** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 19,810 / 20,258 / 21,106 / 21,142 | 1,659 / 1,700 / 1,740 / 1,768 | **Dưới toàn bộ các đường MA** (chưa phá xu hướng giảm) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 23,850 / 18,697 | 1,933 / 1,586 | Drawdown **-19.29%** từ đỉnh 52W, cách đáy 52W **+2.96%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **54.55** | 59.37 | Trung tính, phục hồi nhẹ khỏi vùng quá bán |
| `ATR(14)` / Biến động 1 năm | **343 VND (1.74%)** / **24.31%** | 23 pts (1.41%) / 19.61% | Biến động khá chặt |
| Lợi suất `1W` / `1M` / `3M` | -1.50% / **-3.67%** / -13.60% | -0.86% / -4.57% / -9.06% | Yếu hơn VNINDEX ở 3M (-4.54%), chững lại ở 1M (+0.90%) |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | -12.50% / -6.91% / -6.91% / +42.76% | -12.88% / -9.29% / -3.60% / +45.28% | **Giữ giá YTD tốt hơn VNINDEX (+2.38%)**, 3Y bám sát chỉ số |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` | **-298.95 / -2,487.90 / -8,550.52 tỷ** | -14,462 / -44,341 / -135,231 tỷ | **Áp lực cung ngoại rất lớn**, nhưng đang chậm lại trong tháng 12 |

### 3.2. Bản đồ Volume Profile (tính trực tiếp từ `market_prices_daily`, 20 mức giá)

*Lưu ý: Bảng `public.stock_volume_profile` trên Supabase hiện chưa có bản ghi cho `ACB`; các vùng `POC` và cụm `HVN` dưới đây được tính trực tiếp từ lịch sử OHLCV trên Supabase.*

| Khung nhìn | `POC` (tâm vùng khối lượng lớn nhất) | Top cụm `HVN` chính (% KL giao dịch) | Ý nghĩa cung–cầu |
| :--- | :---: | :--- | :--- |
| **60 phiên** | **20,400 – 20,500** (17.25%) | 20,300–20,400 (10.79%); 21,100–21,200 (9.34%); 20,900–21,000 (9.15%) | **Kháng cự ngắn cực dày ở 20,200–20,600** (~43% KL 60D); hỗ trợ gần tại `19,490–19,630` |
| **120 phiên** | **22,267 – 22,465** (18.52%) | 20,288–20,485 (12.52%); 22,465–22,662 (11.24%); 21,079–21,277 (6.39%) | **Vùng cung kẹp 6 tháng dày đặc tại 22.3–23.0k** (~36.5% KL) |
| **250 phiên (1Y)** | **20,200 – 20,414** (9.54%) | 22,347–22,562 (9.19%); 20,414–20,629 (9.12%); 22,562–22,776 (6.97%) | Toàn bộ vùng trên `22,400` là kháng cự trung hạn lớn |
| **500 phiên (2Y)** | **20,177 – 20,701** (15.35%) | 22,273–22,797 (12.68%); 21,225–21,749 (10.45%) | Vùng cân bằng 2 năm tại **20,177–20,701** & cung kẹp **22,273–22,797** |

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-03` → `2026-12-21`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-03` | 20,200 | 20,300 | 19,850 | 19,850 | 4.30 | 81.54 | -18.19 |
| `2026-12-04` | 19,850 | 20,100 | 19,750 | 20,100 | 5.36 | 78.93 | +22.76 |
| `2026-12-07` | 20,050 | 20,200 | 19,950 | 20,100 | 5.97 | 111.99 | -39.38 |
| `2026-12-08` | 20,000 | 20,250 | 19,950 | 20,000 | 6.32 | 116.93 | +19.31 |
| `2026-12-09` | 20,000 | 20,050 | 19,700 | 20,000 | 7.11 | 126.66 | +21.55 |
| `2026-12-10` | 19,950 | 20,050 | 19,850 | 19,900 | 3.80 | 57.34 | -1.31 |
| `2026-12-11` | 19,800 | 19,950 | 19,700 | 19,900 | 3.28 | 65.03 | +12.51 |
| `2026-12-14` | 19,850 | 20,100 | 19,800 | 19,800 | 5.80 | 112.40 | +18.34 |
| `2026-12-15` | 19,800 | 20,000 | 19,700 | 19,900 | 5.21 | 82.04 | +10.74 |
| `2026-12-21` | 19,750 | 19,950 | 19,700 | 19,700 | 5.53 | *N/A* | *N/A* |

- Giá dao động nén cực chặt trong biên độ hẹp **`19,700 – 20,300`** suốt 10 phiên, liên tục kiểm định đáy **`19,700`** (ngày `12-09`, `12-11`, `12-15`, `12-16`).
- Điểm tích cực về dòng tiền: **Khối ngoại đã quay lại mua ròng 6/7 phiên gần nhất** (từ `12-08` đến `12-15`, tổng `+81.1 tỷ VND`), giảm mạnh áp lực xả so với giai đoạn trước đó (-2.488 tỷ / 60D).
- Thanh khoản 10 phiên (3.3–7.1 triệu CP) thấp hơn TB 60 phiên (`9.6 triệu CP`), cho thấy áp lực bán hoảng loạn đã tạm ngưng nhưng **cầu chủ động bứt phá vẫn chưa xuất hiện**.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`19,350 – 19,750`** (đáy 52W `19,350`, HVN thấp 60D `19,490–19,630`).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`20,200 – 20,600`** (`MA50` `20,310` + `POC 60D`). Vượt `20,600` với `KL > 10–12 triệu CP/phiên` mới xác nhận thoát nền đáy.
- **Mục tiêu trung hạn (Target):** **`21,200`** (`MA100` / HVN) → **`22,300 – 22,900`** (`MA200` + `POC 250D`).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`19,350`** kèm khối lượng tăng mạnh (>12 triệu CP).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) Áp lực `COF` tăng & `CASA` giảm dưới `20%` kéo dài khiến `NIM` khó phục hồi; (ii) `LDR` thuần cao (`128.4%`) buộc tăng huy động/lãi suất đầu vào; (iii) `NPL` nhích lên (`1.19%`) trong khi `LLR` giảm về `90.9%`; (iv) Áp lực xả của khối ngoại có thể quay lại (chưa có xác nhận đảo chiều trung hạn).
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN GIỮ TRONG `WATCHLIST` & RỔ CORE (`10%` sleeve Core)**. Định giá `P/B ~ 1.10x` sát đáy lịch sử cùng chất lượng tài sản tốt và dấu hiệu ngoại ngưng bán ròng ủng hộ việc **nắm giữ và tái cân bằng kỷ luật theo rổ `CORE_DIAMOND10_HPG_EW`**.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/B (ex-MI) ~ 1.10x`, `P/E (ex-MI) ~ 7.10x` (giá `19,700`) | **Active (`CORE`)** | Xác nhận `bsa210 = 0`, `isa21 = 0` trên Supabase; chờ Q4/2026 & `CAR` FY2026 |
