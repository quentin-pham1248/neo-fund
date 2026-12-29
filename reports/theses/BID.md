# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — BID

> **Mã cổ phiếu:** `BID` — Ngân hàng TMCP Đầu tư và Phát triển Việt Nam (BIDV)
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
| Giá đóng cửa (`2026-12-28`) | **22,100 VND** | `market_prices_daily` (**sát đáy 52W `22,000`**) |
| Số CP lưu hành (Q3/2026) | **9,175.44 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-28` | **202,777.2 tỷ VND** | Top 3 vốn hóa ngành Ngân hàng |
| `TOI` TTM / `LNST CĐ mẹ` TTM | **97,613.2 / 34,633.7 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isb38`, `isa22`) |
| `P/B` (**ex-MI**) / `P/E` (**ex-MI**) | **1.03x / 5.85x** | BVPS **21,488 VND** (`bsa210 = 5,856.6 tỷ`, 2.88%); EPS TTM **3,775 VND** |
| `ROE` / `ROA` (Q3/2026 TTM) | **18.09% / 1.01%** | `statistics.roe`, `roa` |
| `NIM` / `CASA` / **`NPL`** / **`LLR`** | **2.10% / 20.61% / 1.85% / 73.43%** | Watch-item: `NPL` tăng & `LLR` giảm sâu |
| `CIR` / `LDR` / **`CAR`** (FY2025) | **34.42% / 108.5% / 9.18%** | `CAR` mỏng nhất nhóm Big 4 |
| Thanh khoản TB 20 phiên | **100.44 tỷ VND/phiên** | `market_prices_daily` |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **8 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` (**73.93M CP**, ~2,250.1 tỷ) |

**Luận điểm cốt lõi:**
BID là ngân hàng có **quy mô tài sản số 1 Việt Nam (`3.49 triệu tỷ VND`, dư nợ `2.56 triệu tỷ`, tiền gửi `2.36 triệu tỷ`)**, duy trì `ROE` ổn định **`18.1%`**, và đang giao dịch ở **`P/B ex-MI = 1.03x`** / **`P/E ex-MI = 5.85x`** (chiết khấu **`-44.6%` / `-56.5%`** so với TB 5 năm). Tuy nhiên, trong 3 ngân hàng Big 4 (`VCB`, `CTG`, `BID`), **BID có chất lượng tài sản và biên lãi yếu nhất**: **`NIM` chỉ `2.10%`**, **`NPL` tăng đều 5 năm lên `1.85%`** trong khi **`LLR` sụt mạnh từ `216.92%` (FY2022) về chỉ còn `73.43%` (Q3/2026)**, và **`CAR` mỏng (`9.18%` FY2025)** buộc phát hành cổ phiếu liên tục (tổng **`+28.5%` pha loãng chỉ riêng trong năm 2026**). Do đó, trong nhóm Big 4 Watchlist, BID xếp **sau `CTG` và `VCB` về mức độ ưu tiên**.

---

## 2. Phân tích Cơ bản (Đặc thù Ngân hàng)

### 2.1. Quy mô Thu nhập & Tăng trưởng (FY2021 – FY2025 & Q4/2025–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thu nhập lãi thuần (`isb27`) | 46,823.3 | 55,959.7 | 56,135.6 | 58,003.0 | 63,295.1 | 19,185.2 | 15,733.7 | 17,804.2 | 17,056.0 | **69,779.1** |
| Lãi thuần dịch vụ (`isb30`) | 6,614.3 | 5,651.4 | 6,569.9 | 7,076.9 | 6,924.2 | 1,765.1 | 1,624.9 | 1,959.1 | 1,858.4 | **7,207.5** |
| **Tổng thu nhập HĐ (`TOI`, `isb38`)** | 62,493.8 | 69,479.6 | 73,013.0 | 81,096.6 | 91,213.9 | 30,072.1 | 20,697.6 | 23,637.2 | 23,206.3 | **97,613.2** |
| Chi phí hoạt động (`OPEX`, `isb39`) | -19,465.3 | -22,714.6 | -25,080.6 | -27,979.5 | -30,427.8 | -9,780.8 | -6,628.0 | -7,483.9 | -7,986.9 | **-31,879.6** |
| **LN thuần trước DP (`PPOP`, `isb40`)** | 43,028.5 | 46,765.0 | 47,932.4 | 53,117.1 | 60,786.2 | 20,291.3 | 14,069.6 | 16,153.3 | 15,219.4 | **65,733.6** |
| Chi phí dự phòng (`isb41`) | -29,480.8 | -23,842.3 | -20,343.5 | -21,040.9 | -22,998.7 | -6,136.2 | -5,498.0 | -5,820.3 | -4,640.5 | **-22,095.0** |
| LNTT (`isa16`) | 13,547.7 | 22,922.6 | 27,588.9 | 32,076.2 | 37,787.5 | 14,155.1 | 8,571.6 | 10,333.0 | 10,578.9 | **43,638.6** |
| **LNST CĐ mẹ (`isa22`)** | 10,540.1 | 18,085.9 | 21,504.9 | 25,212.0 | 29,904.3 | 11,355.9 | 6,800.8 | 8,146.3 | 8,330.7 | **34,633.7** |

**Nhận xét tăng trưởng:**
- **Tăng trưởng lợi nhuận mạnh 5 năm liên tiếp (CAGR `+29.8%/năm` FY2021–FY2025):** `LNST CĐ mẹ` tăng gần **`3.3x`** từ `10,540.1 tỷ` (FY2021) lên `34,633.7 tỷ` (TTM Q3/2026) nhờ quy mô tài sản mở rộng mạnh và chi phí dự phòng hạ nhiệt từ đỉnh `29,480.8 tỷ` (FY2021) về `~22,095 tỷ` TTM.
- **Động lực lợi nhuận lõi (`PPOP`) chậm lại rõ hơn so với `VCB` và `CTG` trong 9T/2026:**
  - Lũy kế 9T/2026, `LNST CĐ mẹ` đạt **`23,277.8 tỷ`** (mới bằng **77.8%** cả năm FY2025 — chậm hơn hẳn `VCB` `93.8%` và `CTG` `92.8%`).
  - Riêng Q3/2026, **`NII` giảm nhẹ `-4.2% QoQ`** (`17,804.2 → 17,056.0 tỷ`) và **`PPOP` giảm `-5.8% QoQ`** (`16,153.3 → 15,219.4 tỷ`). Lợi nhuận sau thuế nhích nhẹ (`+2.3% QoQ`) chủ yếu nhờ **cắt giảm chi phí dự phòng `-20.3% QoQ`** (`-5,820.3 → -4,640.5 tỷ`) — làm bộ đệm `LLR` tiếp tục mỏng đi.
- **Điểm sáng mảng dịch vụ (`isb30`):** Duy trì quy mô tốt **`7,207.5 tỷ` TTM** — gấp đôi `VCB` (`3,625.8 tỷ`).

### 2.2. Hiệu quả Sinh lời, NIM, CASA & Chi phí (CIR)

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`NIM`** (`netInterestMargin`) | 2.92% | 2.93% | 2.58% | 2.33% | 2.13% | 2.09% | 2.11% | **2.10%** |
| Lợi suất TS sinh lãi (`yield`) | 6.29% | 6.33% | 7.02% | 5.57% | 5.21% | 5.22% | 5.42% | **5.72%** |
| Chi phí vốn (`COF`) | 3.59% | 3.63% | 4.75% | 3.44% | 3.25% | 3.30% | 3.50% | **3.82%** |
| **`CASA`** (`casaRatio`) | 19.75% | 18.93% | 20.24% | 20.15% | 21.81% | 20.19% | 20.82% | **20.61%** |
| **`CIR`** (`costToIncome`) | 31.15% | 32.42% | 34.35% | 34.50% | 33.36% | 32.02% | 31.66% | **34.42%** |
| **`ROE`** | 13.06% | 19.34% | 19.36% | 19.12% | 19.11% | 17.77% | 17.65% | **18.09%** |
| **`ROA`** | 0.66% | 0.95% | 0.99% | 1.01% | 1.00% | 0.97% | 0.98% | **1.01%** |

**Điểm nhấn phân tích:**
- **`NIM` thấp nhất nhóm Big 4 (`2.10%`) và chưa bứt phá:** Nén sâu **`-83 bps`** từ `2.93%` (FY2022) về `2.10%`, đi ngang suốt 4 quý gần nhất (`2.13% → 2.09% → 2.11% → 2.10%`), trong khi `VCB` (`2.90%`) và `CTG` (`2.81%`) đều đã mở rộng mạnh.
- **`COF = 3.82%` cao nhất nhóm Big 4** do nền **`CASA` khiêm tốn (`20.61%`)** (thấp hơn `VCB` `33.07%` tới `12.5 điểm %`).
- **`CIR` nhích tăng lên `34.42%` ở Q3/2026**, cao hơn nhiều so với `CTG` (`25.08%`) và `VCB` (`31.57%`) — khiến **`ROA` chỉ đạt `1.01%`** (thấp hơn `CTG` `1.47%` và `VCB` `1.61%`).

### 2.3. Chất lượng Tài sản, Tín dụng & An toàn Vốn

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 1,761,695.8 | 2,120,676.7 | 2,300,868.7 | 2,760,907.0 | 3,330,825.7 | 3,388,221.5 | 3,440,840.9 | **3,493,270.8** |
| VCSH hợp nhất (`bsa78`) | 86,329.0 | 104,118.5 | 122,866.9 | 144,984.2 | 173,552.9 | 190,623.2 | 198,783.3 | **203,019.9** |
| Lợi ích CĐ thiểu số (`bsa210`) | 3,193.9 | 4,723.2 | 4,966.2 | 5,235.1 | 5,563.9 | 5,634.2 | 5,733.5 | **5,856.6** |
| Dư nợ cho vay KH (`bsb104`) | 1,354,632.6 | 1,522,221.7 | 1,777,664.9 | 2,056,082.4 | 2,372,955.1 | 2,429,610.2 | 2,501,807.0 | **2,561,795.2** |
| Tiền gửi KH (`bsb113`) | 1,380,397.8 | 1,473,598.1 | 1,704,690.2 | 1,953,165.5 | 2,222,991.6 | 2,140,960.8 | 2,261,489.1 | **2,360,524.8** |
| **`LDR` (Dư nợ/Tiền gửi)** | 98.1% | 103.3% | 104.3% | 105.3% | 106.7% | 113.5% | 110.6% | **108.5%** |
| **`NPL` (Nợ xấu nhóm 3–5)** | 1.00% | 1.16% | 1.26% | 1.41% | 1.47% | 1.76% | 1.83% | **1.85%** |
| **`LLR` (Bao phủ nợ xấu)** | 214.85% | 216.92% | 180.92% | 131.01% | 99.91% | 86.89% | 75.89% | **73.43%** |
| Chi phí tín dụng (`Credit Cost`) | 2.30% | 1.67% | 1.23% | 1.10% | 1.04% | 1.04% | 0.99% | **0.90%** |
| **`CAR`** *(chỉ công bố kỳ năm)* | 8.97% | 9.34% | 8.60% | 9.03% | **9.18%** | *N/A* | *N/A* | *N/A* |

**Đánh giá chất lượng tài sản & độ an toàn:**
1. **Quy mô bảng cân đối số 1 Việt Nam:** Tổng tài sản chạm **`3.49 triệu tỷ VND`** (gấp `1.98x` năm 2021), tín dụng 9T/2026 tăng `+8.0% YTD` đi cùng tiền gửi `+6.2% YTD` (`LDR = 108.5%`, cao hơn `VCB` `101.9%` nhưng vẫn an toàn hơn nhóm TMCP tư nhân `128–130%`).
2. **Watch-item trọng yếu nhất — `NPL` tăng liên tục & `LLR` sụt giảm mạnh:** **`NPL` tăng đều 5 năm (`1.00% → 1.85%`)** trong khi **`LLR` tụt giảm `-143.5 điểm %` từ `216.92%` (FY2022) về chỉ còn `73.43%` (Q3/2026)** — bộ đệm dự phòng mỏng nhất trong nhóm Big 4 và thậm chí thấp hơn `MBB` (`84.7%`) và `ACB` (`90.9%`).
3. **`CAR` mỏng nhất nhóm Big 4 (`9.18%` FY2025):** Giải thích trực tiếp lý do BID phải liên tục phát hành cổ phiếu trả cổ tức, thưởng CP và riêng lẻ để bổ sung vốn cấp 1.
- **Lưu ý phương pháp:** Không áp dụng `D/E`, `EV/EBITDA`, hay `FCF` cho báo cáo ngân hàng.

### 2.4. Định giá (`P/B` vs `ROE`, ex-MI), Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (loại trừ lợi ích CĐ thiểu số):**
  - `EPS_TTM (ex-MI) = 34,633.7 tỷ / 9,175.44M = 3,775 VND` → **`P/E (ex-MI) = 22,100 / 3,775 = 5.85x`**.
  - `BVPS (ex-MI) = (203,019.9 - 5,856.6) tỷ / 9,175.44M = 21,488 VND` → **`P/B (ex-MI) = 22,100 / 21,488 = 1.03x`** (`MI` chiếm **`2.88%`** VCSH).
- **Lịch sử định giá 5 năm (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (`2026-12-28`, ex-MI) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 23.06x | 14.28x | 11.37x | 12.20x | 6.38x | **13.46x** | **5.85x** *(chiết khấu `-56.5%`)* |
| `P/B` | 2.35x | 2.21x | 1.82x | 1.92x | 1.01x | **1.86x** | **1.03x** *(chiết khấu `-44.6%`)* |

- **So sánh ngang hàng nhóm Big 3 (`2026-12-28` / `2026-Q3`):**

| Ngân hàng | Vốn hóa (tỷ) | `P/E (ex-MI)` | `P/B (ex-MI)` | `ROE` | `NIM` | `COF` | `NPL` | `LLR` | `CAR` (FY25) |
| :--- | ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`BID`** | 202,777 | 5.85x | **1.03x** | 18.09% | 2.10% | 3.82% | 1.85% | 73.4% | 9.18% |
| `CTG` | 212,814 | **5.00x** | **1.03x** | **21.94%** | 2.81% | 3.73% | 1.20% | 160.4% | 9.89% |
| `VCB` | **358,041** | 8.59x | 1.41x | 17.36% | **2.90%** | **2.77%** | **0.71%** | **243.2%** | **11.56%** |

  - *Nhận xét:* Cùng ở **`P/B = 1.03x`**, **`CTG` vượt trội toàn diện hơn `BID`** (`P/E` rẻ hơn `5.00x vs 5.85x`, `ROE` cao hơn `21.9% vs 18.1%`, `NIM` cao hơn `2.81% vs 2.10%`, `NPL` thấp hơn `1.20% vs 1.85%`, và `LLR` gấp đôi `160.4% vs 73.4%`).
- **Chính sách cổ tức & tăng vốn dày đặc (`corporate_events`, 2021–2026):**

| Ngày GDKHQ (`ex_date`) | Loại sự kiện | Chi tiết |
| :---: | :--- | :--- |
| `2026-12-08` | **Cổ tức cổ phiếu** | **18.0%** *(vừa tạo nguồn cung & điều chỉnh kỹ thuật!)* |
| `2026-08-17` | **CP thưởng** | **6.8%** |
| `2026-07-17` | Cổ tức tiền mặt | **450 VND/CP** (năm 2025) |
| `2026-03-24` | Phát hành riêng lẻ | **3.8%** |
| `2025-10-14` | Cổ tức tiền mặt | **450 VND/CP** (năm 2024) |
| `2025-02-28` | Phát hành riêng lẻ | **1.8%** |
| `2024-12-23` | Cổ tức cổ phiếu | **21.0%** |
| `2023-11-28` | Cổ tức cổ phiếu | **12.7%** |
| `2021-12-23` | Tiền mặt + Cổ tức CP | **200 VND/CP** + **25.8% CP** |

  - *Lưu ý:* Riêng trong năm 2026, tổng tỷ lệ phát hành CP (`18.0% + 6.8% + 3.8%`) lên tới **`~28.5%`**, khiến **số CP lưu hành tăng vọt từ `5,058.5M` (FY2021) lên `9,175.4M` (Q3/2026, `+81.4%`)**.
- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **8 quỹ** nắm giữ **`73.93 triệu CP`** (~**`2,250.1 tỷ VND`**), tỷ trọng TB **`4.24%`** (max **`6.82%`** tại `LPLF`) — mức độ bao phủ tổ chức **thấp hơn rất nhiều so với `VCB` (53 quỹ) và `CTG` (43 quỹ)**:

| Quỹ tổ chức | Số CP | Giá trị (tỷ) | Tỷ trọng |
| :--- | ---: | ---: | :---: |
| `LPLF` | 105,000 | 3.17 | **6.82%** |
| `DCDS` | 12,400,000 | 374.48 | 6.64% |
| `VEIL` | 51,632,487 | 1,559.30 | 4.80% |
| `TCFIN` | 896,007 | 27.06 | 4.73% |
| `DCDE` | 1,200,000 | 36.24 | 4.06% |
| `EVESG` | 2,298,426 | 69.41 | 2.95% |

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `BID` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **22,100** | 1,556.94 | **Sát đáy 52W `22,000`** (`-50.22%` từ đỉnh `44,393`) |
| `MA20` / `MA50` / `MA100` / `MA200` | **24,353 / 26,033 / 28,163 / 30,066** | 1,639 / 1,687 / 1,732 / 1,765 | Dưới toàn bộ MA (`-9.2%` vs `MA20`, `-26.5%` vs `MA200`) |
| `RSI(14)` (SMA) | **28.18** | 22.06 | **Quá bán sâu** |
| `ATR(14)` | **664 VND (3.00%)** | 24 pts (1.51%) | Biến động gấp **`2.0x`** VNINDEX |
| Lợi suất `1W` / `1M` / `3M` | -8.30% / -11.17% / -27.38% | -3.81% / -5.86% / -12.42% | Yếu nhất nhóm Big 4 ở khung 1W & 3M |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | -33.54% / -27.57% / -25.85% / **-16.52%** | -16.07% / -12.75% / -12.14% / +41.44% | Underperform nặng (`-58.0%` vs VNINDEX trong 3Y) |
| `ADTV 20D` / Ngoại `20D` / `60D` / `1Y` | **100.44 tỷ** / **-160.91 / -914.22 / -2,659.37 tỷ** | — | Áp lực bán ngoại dai dẳng cả 3 khung |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

*Dữ liệu tính từ lịch sử OHLCV đã điều chỉnh (`market_prices_daily`) bằng `VolumeProfileCalculator(num_bins=50, value_area_pct=0.7)` với `as_of_date = 2026-12-28`.*

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | ---: | ---: | ---: | :--- | :--- | :--- |
| **60D** | 24,027 | **24,729** | 28,705 | 24,495–25,742 (30.99%); 28,393–29,173 (20.75%); 26,990–27,614 (13.11%) | 22,000–23,092 (3.32%); 23,403–24,027 (2.54%); 26,054–26,834 (2.93%) | Kháng cự ngắn dày đặc tại **`24,495–25,742`** (~31.0% KL); vùng dưới `24,027` rất mỏng |
| **120D** | 26,814 | **30,644** | 31,629 | 30,097–31,410 (33.75%); 28,346–29,003 (11.59%); 24,626–24,845 (3.56%) | 22,000–23,094 (1.64%); 23,313–24,188 (2.24%); 31,847–32,942 (2.95%) | **Cung kẹp 6 tháng siêu dày** tại **`30,097–31,410`** (~33.8% KL) |
| **250D** | 26,926 | **30,733** | 37,227 | 30,061–34,092 (50.21%) | 22,000–24,239 (1.59%); 35,883–37,227 (2.13%); 42,601–44,393 (2.31%) | Nửa tổng KL 1 năm dồn ở cụm **`30,061–34,092`** (kháng cự trung hạn rất lớn) |
| **500D** | 27,374 | **31,629** | 33,644 | 28,718–33,644 (62.72%); 27,822–28,270 (3.55%) | 22,000–24,687 (1.71%); 25,135–26,926 (2.54%); 34,988–39,914 (6.57%) | **Vùng cung lịch sử 2 năm** **`28,718–33,644`** chiếm `62.7%` KL |

- **Nhận xét Volume Profile:** Giá đóng cửa snapshot **`22,100 VND`** nằm **sâu dưới `VAL` của cả 4 khung** (`60D: 24,027`, `120D: 26,814`, `250D: 26,926`, `500D: 27,374`) và rơi hẳn vào **vùng `LVN` rất mỏng** (`22,000–24,239` trên 250D chỉ chiếm `1.59%` KL; `22,000–24,687` trên 500D chỉ `1.71%` KL), khiến biên độ trượt giá cao khi xuất hiện áp lực bán. Phía trên, cụm `HVN 60D` **`24,495–25,742`** là kháng cự gần đầu tiên, trong khi cung kẹp dày nhất nằm quanh **`30,061–34,092`** (chồng lấn `POC 120D/250D/500D`).

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GTGD (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 24,300 | 24,800 | 24,250 | 24,800 | 3.10 | 75.17 | +30.29 |
| `2026-12-16` | 24,600 | 24,900 | 24,550 | 24,550 | 1.73 | 42.79 | -11.04 |
| `2026-12-17` | 24,600 | 24,700 | 24,300 | 24,400 | 2.53 | 61.86 | -15.31 |
| `2026-12-18` | 24,550 | 24,900 | 24,400 | 24,850 | 8.39 | 123.77 | **+75.15** |
| `2026-12-21` | 24,700 | 24,800 | 24,050 | 24,100 | 4.77 | 115.79 | **-60.83** |
| `2026-12-22` | 24,050 | 24,300 | 23,600 | 23,650 | 3.48 | 83.13 | -17.72 |
| `2026-12-23` | 23,700 | 23,800 | 23,100 | 23,150 | 4.37 | 101.87 | -22.11 |
| `2026-12-24` | 23,100 | 23,500 | 23,000 | 23,050 | 5.00 | 116.20 | +16.73 |
| `2026-12-25` | 23,050 | 23,450 | 22,650 | 23,000 | 3.75 | 86.38 | -8.60 |
| `2026-12-28` | 23,200 | 23,400 | 22,000 | 22,100 | **6.07** | 137.17 | -11.76 |

*Nguồn: `market_prices_daily` trên Supabase (GTGD khớp lệnh = `total_match_value / 1e9`, Ngoại ròng = `foreign_net_value_total / 1e9`).*

- **Đọc vị VSA & Dòng tiền khối ngoại 10 phiên:**
  1. **Khối ngoại bán ròng tổng cộng `-25.21 tỷ VND` trong 10 phiên (`3 phiên mua / 7 phiên bán`):** Phiên gom đột biến duy nhất là **`12-18` (`+75.15 tỷ`, 60.7% GTGD khớp)** giúp BID giữ tạm vùng `24,850`, nhưng ngay sau đó phiên **`12-21`** ngoại đảo chiều **xả mạnh `-60.83 tỷ`** (52.5% GTGD khớp) kích hoạt nhịp gãy nền `24,000` kéo dài đến cuối kỳ.
  2. **Chưa có tín hiệu hấp thụ cung:** Sau khi thủng `24,000`, giá trượt nhanh trong vùng `LVN` với phiên cuối kỳ `12-28` rơi **`-3.91%`** sát đáy ngày `22,000` kèm `KL` khớp lệnh cao nhất 10 phiên (`6.07M CP`, `137.17 tỷ`) và khối ngoại tiếp tục bán ròng **`-11.76 tỷ`** → lực cầu chưa đủ hấp thụ cung.

### 3.4. Bản đồ Vùng giá Chiến lược
- **Vùng hỗ trợ / Theo dõi tạo đáy (`Watch Accumulation`):** **`21,500 – 22,200`** (đáy 52W `22,000`).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`24,350 – 25,120`** (`MA20` `24,353` & `POC 60D` `24,729–25,119`). Vượt `25,150` kèm `KL > 6M CP` mới xác nhận thoát nhịp giảm.
- **Mục tiêu trung hạn (Target):** **`29,840 – 32,080`** (`MA200` & `POC 120D/250D/500D`).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`21,500`** kèm `KL > 7M CP`.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`
1. **Rủi ro trọng yếu:**
   - **Chất lượng tài sản xấu đi rõ rệt:** **`NPL` tăng 5 năm liên tiếp lên `1.85%`** trong khi **`LLR` giảm sâu từ `216.92%` về `73.43%`**.
   - **Biên lãi mỏng nhất Big 4 (`NIM = 2.10%`):** `COF = 3.82%` cao và `CIR` tăng lên `34.42%`.
   - **`CAR` mỏng (`9.18%`) & cung pha loãng rất lớn:** `+28.5%` cổ phiếu mới chỉ riêng năm 2026 (`+81.4%` trong 5 năm).
   - **Khối ngoại bán ròng cả 3 khung (`-2,659 tỷ / 1Y`)** và ít sự đồng thuận tổ chức (chỉ 8 quỹ).
2. **Đề xuất vị thế (`BANK` / `WATCHLIST`):**
   - **XẾP HẠNG ƯU TIÊN #3 TRONG NHÓM BIG 3 (sau `CTG` và `VCB`).** Dù định giá rất rẻ (`P/B 1.03x`, `P/E 5.85x`), `CTG` mang lại Risk/Reward hấp dẫn hơn hẳn ở cùng mức `P/B 1.03x`.
   - **Điều kiện giải ngân:** Chỉ xem xét khi `BID` giữ vững `21,500–22,000`, ngừng chuỗi tăng `NPL` / phục hồi `LLR` trong BCTC FY2026, và `market_regime_weekly` cải thiện.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/B (ex-MI) 1.03x`, `P/E (ex-MI) 5.85x` (giá `22,100`) | **Active (`BANK / WATCHLIST`)** | Nâng cấp đầy đủ chuẩn `06_thesis_report_guide.md` & mẫu `CTG.md` (FY2021–Q3/2026, so sánh Big 3, cổ tức, 8 quỹ, VP 60–500D, VSA 10P) |
