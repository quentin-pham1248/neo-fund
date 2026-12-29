# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — VCB

> **Mã cổ phiếu:** `VCB` — Ngân hàng TMCP Ngoại thương Việt Nam (Vietcombank)
> **Phân loại doanh nghiệp:** `FINANCIAL — BANK` (Doanh nghiệp Tài chính / Ngân hàng Thương mại Nhà nước — Big 4)
> **Nhóm danh mục neo-fund:** `BANK` / `WATCHLIST` (`public.watchlist.group_type = 'BANK'`, `is_active = true`, `market_tickers.is_watchlist = true`)
> **Lưu ý quy chế:** Chưa nằm trong rổ `CORE`; nếu giải ngân ở sleeve `SATELLITE` sẽ chịu giới hạn trần tỷ trọng và quy tắc `RISK_OFF` bank = `0%` của `neo-fund`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q4/2025–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-28` (`market_prices_daily`)
> **Ngày lập / nâng cấp báo cáo:** `2026-12-29`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **42,850 VND** | `market_prices_daily` (**ngay đáy 52W**) |
| Số CP lưu hành (Q3/2026) | **8,355.68 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-28` | **358,040.9 tỷ VND** | **#1 vốn hóa toàn ngành Ngân hàng** |
| `TOI` TTM / `LNST CĐ mẹ` TTM | **92,311.6 / 41,695.0 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isb38`, `isa22`) |
| `P/B` (**ex-MI**) / `P/E` (**ex-MI**) | **1.41x / 8.59x** | BVPS **30,359 VND** (`bsa210 = 92.4 tỷ`, 0.04% VCSH); EPS TTM **4,990 VND** |
| `ROE` / `ROA` (Q3/2026 TTM) | **17.36% / 1.61%** | `statistics.roe`, `roa` |
| `NIM` / **`CASA`** / **`NPL`** / **`LLR`** | **2.90% / 33.07% / 0.71% / 243.17%** | **Chất lượng tài sản & `COF` (`2.77%`) vô địch hệ thống** |
| `CIR` / `LDR` / `CAR` (FY2025) | **31.57% / 101.9% / 11.56%** | `CAR` cao nhất nhóm Big 4 |
| Thanh khoản TB 20 phiên | **232.53 tỷ VND/phiên** | `market_prices_daily` (siêu thanh khoản) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **53 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` (**267.93M CP**, ~13,381.2 tỷ) |

**Luận điểm cốt lõi:**
VCB là "ngân hàng pháo đài" số 1 Việt Nam về **chất lượng tài sản (`NPL = 0.71%`, `LLR = 243.17%`)**, **chi phí vốn rẻ nhất hệ thống (`COF = 2.77%`, `CASA = 33.07%`)**, và **bộ đệm vốn mạnh nhất Big 4 (`CAR = 11.56%`)**. `NIM` đã xác nhận **tạo đáy và mở rộng 3 quý liên tiếp (`2.64% → 2.66% → 2.75% → 2.90%`)**, đẩy `LNST CĐ mẹ` TTM lên **`41,695.0 tỷ VND`** và thu nhập lãi thuần (`NII`) lập đỉnh mới **`20,386.0 tỷ` ở Q3/2026**. Tại giá **`42,850 VND`** (chiết khấu **`-45.17%`** từ đỉnh 52W `78,146`), **`P/B ex-MI = 1.41x`** và **`P/E ex-MI = 8.59x`** đang ở **vùng định giá rẻ nhất lịch sử 5 năm** (TB 5Y `P/B = 2.39x`, `P/E = 13.44x`). Tuy nhiên, áp lực xả ròng của khối ngoại cực lớn (**`-8,014.2 tỷ / 1Y`**) và **`RSI(14) = 20.96`** quá bán sâu cho thấy nên **chờ phiên cân bằng giữ vững đáy `42,000–43,000`** trước khi giải ngân dài hạn.

---

## 2. Phân tích Cơ bản (Đặc thù Ngân hàng)

### 2.1. Quy mô Thu nhập & Tăng trưởng (FY2021 – FY2025 & Q4/2025–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thu nhập lãi thuần (`isb27`) | 42,272.6 | 53,246.5 | 53,614.4 | 55,405.7 | 58,777.2 | 16,272.6 | 17,651.1 | 19,141.8 | 20,386.0 | **73,451.5** |
| Lãi thuần dịch vụ (`isb30`) | 7,407.1 | 6,839.1 | 5,825.4 | 5,136.6 | 3,523.7 | 918.4 | 943.4 | 859.7 | 904.3 | **3,625.8** |
| **Tổng thu nhập HĐ (`TOI`, `isb38`)** | 56,630.0 | 68,082.8 | 67,764.3 | 68,578.5 | 72,514.2 | 19,329.1 | 21,179.8 | 26,371.6 | 25,431.1 | **92,311.6** |
| Chi phí hoạt động (`OPEX`, `isb39`) | -17,665.9 | -21,250.5 | -21,905.9 | -23,027.4 | -25,255.5 | -7,540.9 | -6,884.1 | -8,449.3 | -8,029.3 | **-30,903.6** |
| **LN thuần trước DP (`PPOP`, `isb40`)** | 38,964.0 | 46,832.3 | 45,858.4 | 45,551.1 | 47,258.7 | 11,788.2 | 14,295.8 | 17,922.3 | 17,401.8 | **61,408.1** |
| Chi phí dự phòng (`isb41`) | -11,478.2 | -9,464.2 | -4,529.9 | -3,315.0 | -3,196.9 | -859.4 | -2,493.1 | -502.6 | -6,184.1 | **-10,039.2** |
| LNTT (`isa16`) | 27,485.8 | 37,368.1 | 41,328.5 | 42,236.1 | 44,061.8 | 10,928.9 | 11,802.7 | 17,419.7 | 11,217.7 | **51,369.0** |
| **LNST CĐ mẹ (`isa22`)** | 21,996.6 | 29,899.0 | 33,101.0 | 33,831.4 | 35,211.4 | 8,662.8 | 9,456.6 | 14,542.3 | 9,033.3 | **41,695.0** |

**Nhận xét tăng trưởng:**
- **Tăng trưởng lợi nhuận bền bỉ 5 năm liên tiếp (CAGR `+12.5%/năm` FY2021–FY2025):** `LNST CĐ mẹ` đi lên đều đặn qua mọi chu kỳ: FY2022 **`+35.9% YoY`**, FY2023 **`+10.7% YoY`**, FY2024 **`+2.2% YoY`**, FY2025 **`+4.1% YoY`**, và bứt phá mạnh lên **`41,695.0 tỷ` TTM Q3/2026** (`+18.4%` so với FY2025).
- **Lợi nhuận lõi (`NII` & `PPOP`) tăng tốc rất mạnh trong 9T/2026:**
  - `NII` tăng liên tục 4 quý (**`16,272.6` → `17,651.1` → `19,141.8` → `20,386.0 tỷ`**, tức **`+25.3%`** so với Q4/2025).
  - Lũy kế 9T/2026, `LNST CĐ mẹ` đạt **`33,032.2 tỷ VND`** (bằng **93.8%** cả năm FY2025 chỉ sau 3 quý).
  - Riêng Q3/2026, `PPOP` vẫn neo ở đỉnh cao **`17,401.8 tỷ` (`-2.9% QoQ`)**; việc `LNST` hạ về `9,033.3 tỷ` chủ yếu do VCB **chủ động tăng trích lập dự phòng lên `-6,184.1 tỷ`** (gấp `12.3x` Q2 `-502.6 tỷ`) để duy trì bộ đệm `LLR > 240%`.
- **Điểm cần lưu ý ở mảng dịch vụ (`isb30`):** Thu nhập thuần từ dịch vụ suy giảm liên tục từ `7,407.1 tỷ` (FY2021) về `3,523.7 tỷ` (FY2025) và đi ngang ở **`3,625.8 tỷ` TTM** — phản ánh cạnh tranh phí thanh toán và bancassurance chậm lại.

### 2.2. Hiệu quả Sinh lời, NIM, CASA & Chi phí (CIR)

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`NIM`** (`netInterestMargin`) | 3.17% | 3.41% | 3.01% | 2.87% | 2.64% | 2.66% | 2.75% | **2.90%** |
| Lợi suất TS sinh lãi (`yield`) | 5.28% | 5.64% | 6.08% | 4.84% | 4.73% | 4.78% | 5.03% | **5.41%** |
| Chi phí vốn (`COF`) | 2.30% | 2.45% | 3.41% | 2.20% | 2.30% | 2.34% | 2.52% | **2.77%** |
| **`CASA`** (`casaRatio`) | 35.68% | 33.92% | 35.17% | 36.72% | 35.42% | 34.21% | 33.93% | **33.07%** |
| **`CIR`** (`costToIncome`) | 30.98% | 31.21% | 32.36% | 33.58% | 34.83% | 32.50% | 32.04% | **31.57%** |
| **`ROE`** | 21.59% | 24.44% | 21.99% | 18.74% | 16.75% | 16.06% | 17.92% | **17.36%** |
| **`ROA`** | 1.60% | 1.85% | 1.81% | 1.72% | 1.56% | 1.50% | 1.66% | **1.61%** |

**Điểm nhấn phân tích:**
- **`NIM` đã xác nhận tạo đáy và hồi phục 3 quý liên tiếp:** Sau chu kỳ nén từ `3.41%` (FY2022) về `2.64%` (FY2025), **`NIM` bật tăng `+26 bps` lên `2.90%` (Q3/2026)** nhờ lợi suất TS sinh lãi tăng **`+68 bps`** (`4.73% → 5.41%`), bù đắp dư sức áp lực tăng `COF` (`+47 bps`).
- **Lợi thế `COF = 2.77%` vô địch toàn ngành:** Thấp hơn `CTG` (`3.73%`) tới **`96 bps`**, thấp hơn `BID` (`3.82%`) tới **`105 bps`**, và thấp hơn cả `MBB` (`4.24%`) tới **`147 bps`** nhờ nền **`CASA` bền bỉ trên `33%`** (quy mô tiền gửi khổng lồ `1.78 triệu tỷ`).
- **`CIR` tối ưu trở lại (`34.83% → 31.57%`)** giúp `ROA` giữ vững **`1.61%`** (cao nhất nhóm Big 4) và `ROE` phục hồi từ đáy Q1/2026 (`16.06%`) lên **`17.36%`**.

### 2.3. Chất lượng Tài sản, Tín dụng & An toàn Vốn

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 1,414,986.3 | 1,813,815.2 | 1,839,724.6 | 2,085,873.5 | 2,442,324.1 | 2,550,963.3 | 2,657,440.6 | **2,682,408.9** |
| VCSH hợp nhất (`bsa78`) | 109,186.4 | 135,646.1 | 165,080.5 | 196,209.2 | 224,587.8 | 234,031.3 | 248,490.5 | **253,761.1** |
| Lợi ích CĐ thiểu số (`bsa210`) | 87.1 | 88.4 | 94.0 | 96.3 | 71.5 | 76.6 | 85.0 | **92.4** |
| Dư nợ cho vay KH (`bsb104`) | 960,750.0 | 1,145,066.2 | 1,270,359.0 | 1,449,198.9 | 1,673,525.7 | 1,754,926.3 | 1,758,168.1 | **1,816,093.3** |
| Tiền gửi KH (`bsb113`) | 1,135,323.9 | 1,243,468.5 | 1,395,697.6 | 1,514,664.9 | 1,672,534.8 | 1,682,032.4 | 1,728,820.6 | **1,781,703.0** |
| **`LDR` (Dư nợ/Tiền gửi)** | 84.6% | 92.1% | 91.0% | 95.7% | 100.1% | 104.3% | 101.7% | **101.9%** |
| **`NPL` (Nợ xấu nhóm 3–5)** | 0.64% | 0.68% | 0.98% | 0.96% | 0.58% | 0.62% | 0.61% | **0.71%** |
| **`LLR` (Bao phủ nợ xấu)** | 424.36% | 316.86% | 230.30% | 223.31% | 257.16% | 253.36% | 279.28% | **243.17%** |
| Chi phí tín dụng (`Credit Cost`) | 1.31% | 0.90% | 0.38% | 0.24% | 0.20% | 0.30% | 0.27% | **0.57%** |
| **`CAR`** *(chỉ công bố kỳ năm)* | 9.31% | 9.95% | 11.39% | 12.16% | **11.56%** | *N/A* | *N/A* | *N/A* |

**Đánh giá chất lượng tài sản & độ an toàn:**
1. **Chất lượng tài sản số 1 tuyệt đối toàn hệ thống:** **`NPL = 0.71%`** (chỉ bằng một nửa `CTG` `1.20%`, chưa tới một nửa `BID` `1.85%` và `MBB` `1.67%`). **`LLR = 243.17%`** là lớp đệm dự phòng dày nhất ngành (gấp `1.52x` `CTG`, `2.87x` `MBB`, và `3.31x` `BID`).
2. **Thanh khoản bảng cân đối lành mạnh nhất:** Tín dụng 9T/2026 tăng **`+8.5% YTD`** đi sát với huy động **`+6.5% YTD`**, giữ **`LDR` thuần chỉ `101.9%`** (thấp hơn rất xa nhóm TMCP tư nhân `128–130%`).
3. **Bộ đệm vốn `CAR` mạnh nhất Big 4 (`11.56%` FY2025):** Vượt xa `CTG` (`9.89%`) và `BID` (`9.18%`), giúp VCB không chịu áp lực pha loãng gấp trong ngắn hạn.
- **Lưu ý phương pháp:** Không áp dụng `D/E`, `EV/EBITDA`, hay `FCF` cho báo cáo ngân hàng.

### 2.4. Định giá (`P/B` vs `ROE`, ex-MI), Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (loại trừ lợi ích CĐ thiểu số):**
  - `EPS_TTM (ex-MI) = 41,695.0 tỷ / 8,355.68M = 4,990 VND` → **`P/E (ex-MI) = 42,850 / 4,990 = 8.59x`**.
  - `BVPS (ex-MI) = (253,761.1 - 92.4) tỷ / 8,355.68M = 30,359 VND` → **`P/B (ex-MI) = 42,850 / 30,359 = 1.41x`** (`MI` chỉ chiếm **`0.04%`** VCSH).
- **Lịch sử định giá 5 năm (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (`2026-12-28`, ex-MI) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 15.08x | 14.28x | 16.75x | 10.33x | 10.75x | **13.44x** | **8.59x** *(rẻ nhất 5Y, `-36.1%`)* |
| `P/B` | 2.72x | 2.80x | 3.09x | 1.64x | 1.69x | **2.39x** | **1.41x** *(rẻ nhất 5Y, `-41.0%`)* |

- **So sánh ngang hàng nhóm Big 3 (`2026-12-28` / `2026-Q3`):**

| Ngân hàng | Vốn hóa (tỷ) | `P/E (ex-MI)` | `P/B (ex-MI)` | `ROE` | `NIM` | `COF` | `NPL` | `LLR` | `CAR` (FY25) |
| :--- | ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`VCB`** | **358,041** | 8.59x | 1.41x | 17.36% | **2.90%** | **2.77%** | **0.71%** | **243.2%** | **11.56%** |
| `CTG` | 212,814 | **5.00x** | **1.03x** | **21.94%** | 2.81% | 3.73% | 1.20% | 160.4% | 9.89% |
| `BID` | 202,777 | 5.85x | **1.03x** | 18.09% | 2.10% | 3.82% | 1.85% | 73.4% | 9.18% |

- **Chính sách cổ tức & tăng vốn (`corporate_events`, 2021–2026):**

| Ngày GDKHQ (`ex_date`) | Loại sự kiện | Chi tiết |
| :---: | :--- | :--- |
| `2026-07-23` | Cổ tức tiền mặt | **450 VND/CP** (năm 2025) |
| `2025-10-03` | Cổ tức tiền mặt | **450 VND/CP** (năm 2024) |
| `2025-03-12` | **Cổ tức cổ phiếu** | **49.5%** (tăng mạnh vốn điều lệ lên 83.6 nghìn tỷ) |
| `2023-07-25` | Cổ tức cổ phiếu | **18.1%** |
| `2021-12-22` | Tiền mặt + Cổ tức CP | **1,200 VND/CP** + **27.6% CP** (năm 2020) |

  - *Nhận xét:* Tỷ suất cổ tức tiền mặt thấp (`~1.05%/năm`), nhưng VCB ưu tiên giữ lại lợi nhuận để chia cổ tức CP quy mô lớn nhằm duy trì `CAR > 11.5%`.
- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **53 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **`267.93 triệu CP`** (giá trị thị trường **`13,381.2 tỷ VND`** — lớn nhất nhóm Big 4), tỷ trọng TB **`5.13%`** (max **`14.71%`** tại `FUCTVGF4`):

| Quỹ tổ chức | Số CP | Giá trị (tỷ) | Tỷ trọng | Quỹ tổ chức | Số CP | Giá trị (tỷ) | Tỷ trọng |
| :--- | ---: | ---: | :---: | :--- | ---: | ---: | :---: |
| `FUCTVGF4` | 540,000 | 26.84 | **14.71%** | `CHINA TRUST VN` | 152,843,064 | 7,596.30 | 7.50% |
| `FUCTVGF5` | 440,000 | 21.87 | **14.42%** | `KPHO` | 402,100 | 19.98 | 7.39% |
| `LPLF` | 85,000 | 4.22 | 9.08% | `VINACAPITAL-VMEEF` | 2,728,160 | 135.59 | 7.11% |
| `MAFEQI` | 649,250 | 32.27 | 8.20% | `ACBC-AGF` | 135,000 | 6.71 | 6.80% |
| `K-VIETNAM` | 8,704,402 | 432.61 | 7.60% | `VLGF` | 4,753,817 | 236.26 | 6.68% |

  - *Nhận xét:* VCB có độ phủ tổ chức dày đặc từ cả **ETF ngoại lớn** (`CHINA TRUST VN`, `VNM-ETF`, `FUBON FTSE VN`, `FUESSVFL`) lẫn **quỹ chủ động nội/ngoại** (`VEIL`, `VFMVSF`, `VinaCapital`, `VLGF`) — là cổ phiếu trụ cột ("must-own") của dòng vốn tổ chức.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `VCB` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **42,850** | 1,556.94 | **Ngay đáy 52W `42,850`** (`-45.17%` từ đỉnh `78,146`) |
| `MA20` / `MA50` / `MA100` / `MA200` | **47,240 / 51,075 / 54,750 / 57,219** | 1,639 / 1,687 / 1,732 / 1,765 | Dưới toàn bộ MA (`-9.3%` vs `MA20`, `-25.1%` vs `MA200`) |
| `RSI(14)` (SMA) | **20.96** | 22.06 | **Cực kỳ quá bán** (thấp hơn cả VNINDEX) |
| `ATR(14)` | **1,100 VND (2.57%)** | 24 pts (1.51%) | Biến động gấp `1.7x` thị trường |
| Lợi suất `1W` / `1M` / `3M` | -5.41% / -12.91% / -26.12% | -3.81% / -5.86% / -12.42% | Yếu hơn VNINDEX ở mọi khung ngắn hạn |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | -30.31% / -24.85% / -24.46% / **-19.77%** | -16.07% / -12.75% / -12.14% / +41.44% | Underperform nặng (`-61.2%` vs VNINDEX trong 3Y) |
| `ADTV 20D` / Ngoại `20D` / `60D` / `1Y` | **232.53 tỷ** / **-235.35 / -1,614.90 / -8,014.21 tỷ** | — | Áp lực cung ngoại rất lớn nhưng 20D giảm tốc |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 49,070 | **57,001** | 58,400 | `55,912–57,467` (25.85%); `53,424–54,668` (15.00%); `49,070–50,314` (12.54%) | `51,558–53,113` (3.31%); `45,960–46,893` (2.29%); `42,850–43,783` (1.28%) | Kháng cự ngắn dày đặc vùng `49.1k–57.5k`; dưới `49k` thanh khoản mỏng |
| **120D** | 53,609 | **58,247** | 61,029 | `57,690–60,658` (40.41%); `56,206–57,319` (12.38%); `53,609–54,351` (6.39%) | `51,012–53,238` (3.47%); `42,850–45,076` (3.13%); `45,447–46,931` (2.29%) | Cung kẹp 6 tháng siêu dày tại `57.7k–60.7k` (>40% KL) |
| **250D** | 54,145 | **59,439** | 67,557 | `56,262–62,616` (53.55%) | `42,850–49,203` (4.55%); `49,909–53,439` (2.74%); `66,145–68,263` (1.92%) | Kháng cự lớn 1 năm hội tụ tại `56.3k–62.6k` (>53% KL) |
| **500D** | 55,557 | **60,851** | 64,734 | `55,557–65,439` (75.12%) | `42,850–53,439` (5.03%); `73,205–78,146` (2.70%) | Vùng cân bằng lịch sử 2 năm cực dày `55.6k–65.4k` (75.1% KL) |

**Nhận xét Volume Profile:** Tại giá đóng cửa snapshot **`42,850 VND`** (`2026-12-28`), VCB đang nằm **rất sâu bên dưới `VAL` của cả 4 khung (`60D: 49,070`, `120D: 53,609`, `250D: 54,145`, `500D: 55,557`)** và rơi thẳng vào **vùng `LVN` mỏng kéo dài `42,850–49,203` (`4.55%` KL 250D) / `42,850–53,439` (`5.03%` KL 500D)** — giải thích vì sao biên độ trượt giá rất nhanh khi thiếu nền đỡ lịch sử. Nếu hồi phục kỹ thuật, vùng `49,070–50,314` (`HVN 60D`) là cản đầu tiên, tiếp đến tường cung lớn `56,262–62,616` (`POC/HVN 120D–500D`).

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 47,850 | 47,850 | 47,200 | 47,500 | 4.82 | 227.38 | -33.89 |
| `2026-12-16` | 47,450 | 47,850 | 47,250 | 47,250 | 3.87 | 174.54 | **-74.10** |
| `2026-12-17` | 47,250 | 47,450 | 46,850 | 46,850 | 4.73 | 222.58 | **-69.12** |
| `2026-12-18` | 47,100 | 47,800 | 46,700 | 46,700 | 6.09 | 272.41 | **+34.08** |
| `2026-12-21` | 46,900 | 47,050 | 45,050 | 45,300 | **8.42** | 360.63 | **-81.60** |
| `2026-12-22` | 45,200 | 46,150 | 45,100 | 45,400 | 6.45 | 266.81 | -17.60 |
| `2026-12-23` | 45,500 | 45,600 | 44,850 | 45,000 | 5.16 | 228.29 | -38.25 |
| `2026-12-24` | 44,800 | 45,400 | 44,050 | 44,050 | 6.64 | 280.52 | **+16.83** |
| `2026-12-25` | 44,150 | 44,650 | 43,650 | 43,950 | 6.59 | 237.06 | -27.85 |
| `2026-12-28` | 43,900 | 44,600 | 42,850 | 42,850 | 5.16 | 221.30 | **+20.65** |

- **Đọc vị VSA & Cấu trúc cung–cầu:**
  1. **Tổng 10 phiên khối ngoại bán ròng `-270.84 tỷ` (bán 7/10 phiên):** Áp lực xả tập trung nặng nhất ở giai đoạn gãy nền **`12-16` (`-74.10 tỷ`), `12-17` (`-69.12 tỷ`)** và đặc biệt phiên **`12-21` (`-81.60 tỷ`, `GTGD 360.63 tỷ`, `-3.00%`)** khi VCB đánh mất mốc `46,700` kèm `KL` đột biến `8.42M CP`.
  2. **Nhịp giảm có dấu hiệu giảm tốc khối lượng:** Các phiên `12-22 → 12-28` trượt dần về đáy mới **`42,850`** nhưng `KL` co về `5.16M CP` (giảm **`-39%`** so với phiên gãy nền `12-21`).
  3. **Tín hiệu hấp thụ cung ngoại bước đầu nhưng chưa đảo chiều:** Khối ngoại **mua ròng 2/3 phiên cuối** (`12-24`: **`+16.83 tỷ`**, `12-28`: **`+20.65 tỷ`**), song giá đóng cửa vẫn ở mức thấp nhất phiên (`42,850`), cho thấy lực cung nội địa vẫn chưa được hấp thụ hoàn toàn. Cần **1–2 phiên rút chân / đi ngang trên `42,000`** để xác nhận tạo đáy.

### 3.4. Bản đồ Vùng giá Chiến lược
- **Vùng hỗ trợ / Theo dõi tạo đáy (`Watch Accumulation`):** **`42,000 – 43,000`** (đáy 52W `42,850`).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`47,240 – 51,075`** (`MA20` `47,240` → `MA50` `51,075`). Vượt `47,500` kèm `KL > 7M CP` xác nhận kết thúc nhịp bán tháo.
- **Mục tiêu trung hạn (Target):** **`56,970 – 60,500`** (hội tụ `POC 60D/120D/250D/500D` & `MA200`).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`42,000`** kèm `KL > 8M CP`.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`
1. **Rủi ro trọng yếu:**
   - **Áp lực bán ròng cực lớn từ khối ngoại (`-8,014 tỷ / 1Y`)** — là lực cản chính khiến VCB giảm sâu nhất lịch sử dù cơ bản tốt.
   - **Mảng dịch vụ thu hẹp:** Giảm một nửa từ `7,407 tỷ` (FY2021) về `3,626 tỷ` TTM.
   - **Tỷ suất cổ tức tiền mặt thấp (`450 VND/CP`, `1.05%/năm`)** và định giá `P/B` vẫn cao hơn `CTG`/`BID` (`1.41x` vs `1.03x`).
   - **Kỹ thuật chưa xác nhận tạo đáy:** `RSI(14) = 20.96`, đóng cửa thấp nhất ngày `42,850`.
2. **Đề xuất vị thế (`BANK` / `WATCHLIST`):**
   - **XẾP HẠNG ƯU TIÊN #2 TRONG NHÓM BIG 3 (sau `CTG` nhờ định giá rẻ hơn của `CTG`, trước `BID`).** Chất lượng tài sản **số 1 hệ thống**, định giá rẻ nhất **lịch sử 5 năm (`P/B 1.41x`, `P/E 8.59x`)**, `NIM` hồi phục 3 quý liên tiếp.
   - **Điều kiện giải ngân:** Chờ phiên xác nhận **giữ vững `42,000–43,000`** kèm khối ngoại ngưng bán ròng bền vững và `market_regime_weekly` cải thiện.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/B (ex-MI) 1.41x`, `P/E (ex-MI) 8.59x` (giá `42,850`) | **Active (`BANK / WATCHLIST`)** | Nâng cấp đầy đủ chuẩn `06_thesis_report_guide.md` & mẫu `CTG.md` (FY2021–Q3/2026, so sánh Big 3, 53 quỹ, VP 60–500D, VSA 10P) |
