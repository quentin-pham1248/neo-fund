# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — VPB

> **Mã cổ phiếu:** `VPB` — Ngân hàng TMCP Việt Nam Thịnh Vượng (VPBank)
> **Phân loại doanh nghiệp:** `FINANCIAL — BANK` (Doanh nghiệp Tài chính / Ngân hàng Thương mại)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Lưu ý quy chế:** Do nằm trong rổ `CORE`, `VPB` **không chịu** giới hạn trần `10%/mã` hay quy tắc `RISK_OFF` bank = `0%` của `SATELLITE`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **18,900 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **10,000.00 triệu CP** | `statistics.numberOfSharesMktCap` *(sau chia cổ tức CP 26.04% `2026-09-24`)* |
| Vốn hóa ước tính tại `2026-12-21` | **189,000.0 tỷ VND** | `18,900 × 10,000.00M` |
| `TOI` TTM / `LNST CĐ mẹ` TTM | **87,891.0 / 31,184.1 tỷ VND** | Tổng Q4/2025 → Q3/2026 (**TOI lớn nhất rổ Bank Core**) |
| `P/B` (**ex-MI**) / `P/E` (**ex-MI**) | **1.01x / 6.06x** | BVPS **18,696 VND** (`bsa210 = 13,115.2 tỷ`, **6.56%**); EPS TTM **3,118 VND** |
| `ROE` / `ROA` (Q3/2026 TTM) | **16.45% / 2.17%** | `statistics.roe`, `statistics.roa` |
| **`NIM`** / **`CIR`** / `NPL` / `LLR` | **5.09% / 21.77% / 3.12% / 53.99%** | `statistics.*` (**NIM & CIR số 1 nhóm Bank Core**) |
| Thanh khoản TB 20 phiên / 60 phiên | **251.00 / 334.99 tỷ VND/phiên** | `market_prices_daily.total_match_value` |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **50 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` |

**Luận điểm cốt lõi:**
VPB là câu chuyện **phục hồi chu kỳ lợi nhuận ấn tượng nhất nhóm ngân hàng Core**: `LNST CĐ mẹ` tăng gấp **3.1 lần** từ đáy FY2023 (`9,973.9 tỷ`) lên **`31,184.1 tỷ TTM Q3/2026`**, `ROE` bật tăng từ `6.98%` lên **`16.45%`**, trong khi **`NIM` dẫn đầu tuyệt đối nhóm (`5.09%`)**, **`CIR` thấp kỷ lục (`21.77%`)** và `NPL` cải thiện đều qua 4 năm từ `5.73%` (FY2022) về **`3.12%`**. Ở mức giá **`18,900 VND` (`P/B ex-MI = 1.01x`, `P/E ex-MI = 6.06x`)**, cổ phiếu đang định giá **rẻ nhất nhóm Bank Core về `P/B`** trong khi đà bán ròng khối ngoại đã thu hẹp cực mạnh (**-38.4 tỷ / 20D** so với -1,261.5 tỷ / 60D).

---

## 2. Phân tích Cơ bản (Đặc thù Ngân hàng)

### 2.1. Quy mô Thu nhập & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thu nhập lãi thuần (`isb27`) | 34,348.8 | 41,021.1 | 38,174.7 | 50,002.4 | 58,662.7 | 16,960.6 | 17,973.5 | 18,158.2 | **69,859.5** |
| Lãi thuần từ dịch vụ (`isb30`) | 4,059.0 | 6,437.8 | 7,211.9 | 5,204.3 | 7,381.7 | 2,064.5 | 3,490.1 | 3,088.9 | **11,121.1** |
| **Tổng thu nhập HĐ (`TOI`, `isb38`)** | 44,301.5 | 57,797.1 | 49,739.5 | 62,255.1 | 74,653.8 | 19,908.2 | 23,483.6 | 22,083.6 | **87,891.0** |
| Chi phí hoạt động (`OPEX`, `isb39`) | -10,718.9 | -14,115.7 | -13,941.2 | -14,339.7 | -18,630.3 | -4,318.3 | -4,614.1 | -4,807.9 | **-19,664.6** |
| **LN thuần trước DP (`PPOP`, `isb40`)** | 33,582.5 | 43,681.4 | 35,798.3 | 47,915.3 | 56,023.5 | 15,589.9 | 18,869.6 | 17,275.7 | **68,226.4** |
| Chi phí dự phòng (`isb41`) | -19,218.8 | -22,461.2 | -24,994.4 | -27,902.6 | -25,398.5 | -7,669.1 | -7,910.4 | -6,244.8 | **-28,086.3** |
| LNTT (`isa16`) | 14,363.8 | 21,220.1 | 10,803.9 | 20,012.7 | 30,624.9 | 7,920.8 | 10,959.2 | 11,030.9 | **40,140.1** |
| **LNST CĐ mẹ (`isa22`)** | 11,721.2 | 18,168.0 | 9,973.9 | 15,778.8 | 23,989.9 | 6,198.7 | 8,384.6 | 8,643.6 | **31,184.1** |

*Ghi chú: Số liệu Q4/2025 được tính trong TTM: `NII = 16,767.2`, `NFI = 2,477.6`, `TOI = 22,415.5`, `OPEX = -5,924.2`, `PPOP = 16,491.3`, `Dự phòng = -6,262.1`, `LNTT = 10,229.2`, `LNST CĐ mẹ = 7,957.1` tỷ VND.*

**Nhận xét tăng trưởng:**
- **Phục hồi chữ V mạnh mẽ sau đáy FE Credit 2023:** Sau khi `LNST CĐ mẹ` sụt giảm về `9,973.9 tỷ` (FY2023), VPB bật tăng **+58.2% YoY** (FY2024: `15,778.8 tỷ`), tiếp tục **+52.0% YoY** (FY2025: `23,989.9 tỷ`) và đạt **`31,184.1 tỷ` TTM Q3/2026** (**+30.0%** so với FY2025). `TOI` TTM vượt mốc **87.9 nghìn tỷ VND** — **lớn nhất nhóm ngân hàng Core**.
- **Động lực 9T/2026 bùng nổ ở cả 3 quý:**
  - **Q1/2026:** `NII` **+27.0% YoY** (`16,960.6 tỷ`), `TOI` **+27.9% YoY**, `LNST CĐ mẹ` **+59.2% YoY** (`6,198.7 tỷ` vs `3,894.9 tỷ`).
  - **Q2/2026:** `NII` **+33.4% YoY** (`17,973.5 tỷ`), `TOI` **+42.0% YoY**, `PPOP` **+55.6% YoY** (`18,869.6 tỷ`), `LNST CĐ mẹ` **+72.4% YoY** (`8,384.6 tỷ` vs `4,862.4 tỷ`).
  - **Q3/2026:** `NII` đạt kỷ lục **18,158.2 tỷ** (**+20.6% YoY**), `TOI` **+9.7% YoY** (`22,083.6 tỷ`), `LNST CĐ mẹ` **+18.8% YoY** và **+3.1% QoQ** (`8,643.6 tỷ`) nhờ chi phí dự phòng giảm mạnh xuống `-6,244.8 tỷ` (-21.1% QoQ).

### 2.2. Hiệu quả Sinh lời, NIM, CASA & Chi phí (CIR)

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`NIM`** (`netInterestMargin`) | 7.70% | 7.61% | 5.69% | 5.92% | 5.57% | 5.26% | 5.24% | **5.09%** |
| Lợi suất TS sinh lãi (`yield`) | 11.40% | 11.54% | 11.40% | 9.66% | 9.61% | 9.35% | 9.70% | **9.95%** |
| Chi phí vốn (`COF`)* | 4.12% | 4.43% | 6.62% | 4.42% | 4.77% | 4.77% | 5.17% | **5.60%** |
| **`CASA`** (`casaRatio`) | 22.37% | 17.74% | 17.44% | 14.15% | 14.45% | 13.93% | 12.75% | **13.61%** |
| **`CIR`** (`costToIncome`)* | 24.20% | 24.42% | 28.03% | 23.03% | 24.96% | 21.69% | 19.65% | **21.77%** |
| Tỷ trọng thu ngoài lãi (`nonII`)** | 28.97% | 40.86% | 30.29% | 26.82% | 27.20% | 17.20% | 30.49% | **21.38%** |
| **`ROE`** | 16.51% | 17.82% | 6.98% | 11.14% | 14.87% | 15.50% | 16.62% | **16.45%** |
| **`ROA`** | 2.38% | 2.87% | 1.17% | 1.84% | 2.23% | 2.14% | 2.24% | **2.17%** |

*\*Ghi chú kiểm chứng: Trên Supabase (`raw_json->'statistics'`), các trường `costToIncome`, `averageCostOfFinancing`, `loansLossReservesToNPLs`, `provisionToOutstandingLoans` lưu dấu âm theo quy ước chi phí/dự phòng của Vietcap; báo cáo trình bày giá trị tuyệt đối theo chuẩn phân tích ngân hàng.*
*\*\*Chỉ tiêu `nonII` trích theo trường `non_ii_pct` của Vietcap trên Supabase (theo công thức `(TOI - NII)/TOI` thuần đạt `17.78%` tại Q3/2026).*

**Điểm nhấn phân tích:**
- **`NIM` dẫn đầu tuyệt đối nhóm (`5.09%`) dù đang nén dần:** Do cơ cấu cho vay bán lẻ/tiêu dùng/tài chính tiêu dùng (`FE Credit`), lợi suất TS sinh lãi của VPB lên tới **`9.95%`** (+60 bps từ Q1). Tuy nhiên, `COF` tăng nhanh (`4.77% → 5.60%`) trong bối cảnh `CASA` thấp (**`13.61%`**) đã kéo `NIM` từ `5.57%` (FY2025) về `5.09%` (Q3/2026).
- **`CIR` xuất sắc số 1 nhóm (`21.77%`):** Kiểm soát chi phí vận hành cực chặt (`OPEX` chỉ `19,664.6 tỷ` trên `TOI` `87,891.0 tỷ` TTM), tạo ra lớp đệm **`PPOP = 68,226.4 tỷ TTM`** đủ sức hấp thụ mức trích lập dự phòng lớn (`-28,086.3 tỷ`).
- **`ROE` phục hồi vững chắc lên `16.45%`:** Cao hơn `ACB` (`16.23%`) và `TCB` (`15.22%`), khẳng định hiệu quả sinh lời đã quay lại vùng trước chu kỳ suy giảm 2023.

### 2.3. Chất lượng Tài sản, Tín dụng & An toàn Vốn

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 547,409.4 | 631,012.9 | 817,566.9 | 923,847.6 | 1,260,149.6 | 1,372,010.0 | 1,502,526.4 | **1,610,786.7** |
| VCSH hợp nhất (`bsa78`) | 86,278.1 | 103,501.9 | 139,795.5 | 147,275.3 | 180,275.6 | 186,604.8 | 191,215.3 | **200,078.3** |
| Lợi ích CĐTS (`bsa210`) | 7,906.5 | 6,664.3 | 5,164.5 | 5,370.3 | 12,372.3 | 12,503.1 | 12,896.0 | **13,115.2** |
| **VCSH CĐ mẹ (`bsa78 - bsa210`)** | 78,371.7 | 96,837.7 | 134,631.0 | 141,905.0 | 167,903.3 | 174,101.7 | 178,319.4 | **186,963.0** |
| Dư nợ cho vay KH (`bsb104`) | 355,281.2 | 438,338.0 | 566,271.3 | 697,771.1 | 943,901.6 | 1,040,917.2 | 1,161,401.5 | **1,212,143.8** |
| Tiền gửi KH (`bsb113`) | 241,837.0 | 303,151.4 | 442,368.4 | 485,666.5 | 628,044.6 | 682,719.4 | 732,887.4 | **793,047.4** |
| Tăng trưởng tín dụng (kỳ) | +22.17% | +23.38% | +29.19% | +22.36% | +35.27% | +10.28% | +11.57% | +4.37% |
| Tăng trưởng tiền gửi (kỳ) | +3.60% | +25.35% | +45.92% | +9.79% | +29.32% | +8.71% | +7.35% | +8.21% |
| **`LDR`** (Dư nợ / Tiền gửi KH) | 146.91% | 144.59% | 128.01% | 143.67% | 150.29% | 152.47% | 158.47% | **152.85%** |
| **`NPL`** (Nợ xấu nhóm 3–5) | 4.57% | 5.73% | 5.02% | 4.20% | 3.33% | 3.58% | 3.28% | **3.12%** |
| **`LLR`** (Bao phủ nợ xấu)* | 60.89% | 54.40% | 52.06% | 56.17% | 55.39% | 52.80% | 56.17% | **53.99%** |
| Chi phí tín dụng (`Credit Cost`)* | 5.95% | 5.66% | 4.98% | 4.43% | 3.09% | 2.85% | 2.81% | **2.58%** |
| **`CAR`** | 14.30% | 14.90% | 17.07% | 15.50% | **14.35%** | *N/A** | *N/A** | *N/A** |

*\*Ghi chú kiểm chứng: Dữ liệu `statistics.car` trên Supabase chủ yếu công bố cho kỳ năm (FY2025 = `14.35%`); các quý Q1–Q3/2026 hiển thị `0.00` (chưa cập nhật số liệu quý; riêng Q2/2025 từng ghi nhận `13.81%`). Các chỉ số `LLR`, `Credit Cost` trình bày theo giá trị tuyệt đối.*

**Đánh giá chất lượng & điểm cần lưu ý:**
- **Điểm mạnh rõ rệt:** Quy mô tổng tài sản bứt phá lên **`1.61 triệu tỷ VND`** (+27.8% YTD!), VCSH hợp nhất **vượt 200 nghìn tỷ VND** (`VCSH CĐ mẹ = 186.96 nghìn tỷ`). **`NPL` giảm liên tục từ `5.73%` (2022) → `3.12%` (Q3/2026)** và **`Credit Cost` giảm hơn một nửa từ `5.95%` (2021) → `2.58%` (Q3/2026)**. **`CAR` FY2025 ở mức `14.35%`** hỗ trợ mở rộng tín dụng thần tốc (+28.4% YTD riêng 9T/2026).
- **Điểm cần theo dõi (Watch-item):**
  1. **`LDR` thuần (Dư nợ / Tiền gửi KH) cao nhất nhóm ở `152.85%`** (dù đã hạ nhiệt từ đỉnh `158.47%` Q2/2026 nhờ tiền gửi Q3 tăng +8.21% QoQ) — phản ánh sự phụ thuộc lớn vào nguồn vốn bán buôn, giấy tờ có giá và vay tổ chức tín dụng, dễ làm `COF` nhạy cảm khi lãi suất tăng.
  2. **`NPL = 3.12%` vẫn cao nhất nhóm Bank Core**, đi kèm **`LLR` mỏng (`53.99%`)** — bộ đệm rủi ro phụ thuộc vào khả năng tạo `PPOP` cực lớn thay vì dự phòng sẵn có.
- **Lưu ý phương pháp:** Không áp dụng `D/E`, `EV/EBITDA`, hay `FCF` cho báo cáo ngân hàng `VPB`.

### 2.4. Định giá (`P/B` vs `ROE`, ex-MI), Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares` = `31,184.1 tỷ / 10,000.00M` = **`3,118 VND`** → **`P/E (ex-MI) = 6.06x`** (tại `18,900 VND`; Vietcap Q3/2026: `6.48x`).
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares` = `(200,078.3 - 13,115.2) tỷ / 10,000.00M` = **`18,696 VND`** → **`P/B (ex-MI) = 1.01x`** (tại `18,900 VND`; Vietcap Q3/2026: `1.08x`).
  - **Lưu ý trọng yếu về Lợi ích CĐTS (`MI`):** `VPB` có **`bsa210` lớn nhất nhóm ngân hàng Core (`13,115.2 tỷ`, chiếm `6.56%` VCSH)** (tăng mạnh từ `5,370.3 tỷ` FY2024 lên `12,372.3 tỷ` FY2025, gắn với các công ty con như `FE Credit`, `VPBankS`). Việc loại trừ `MI` là bắt buộc để tính đúng giá trị sổ sách của cổ đông ngân hàng mẹ.
- **Định giá lịch sử (Vietcap `statistics`):**
  - `P/B`: FY2021–2025 dao động **`0.95x – 1.60x`** (FY2021 `1.03x`, FY2022 `1.34x`, FY2023 `1.13x`, FY2024 `1.60x`, FY2025 `0.95x`).
  - `P/E`: FY2021–2025 dao động **`6.74x – 15.27x`** (FY2021 `6.88x`, FY2022 `7.13x`, FY2023 `15.27x`, FY2024 `14.41x`, FY2025 `6.74x`).
  - **Nhận định `P/B` vs `ROE`:** Với `ROE` đạt **`16.45%`** và lợi nhuận tăng tốc `+30% TTM vs FY2025`, mức **`P/B (ex-MI) = 1.01x`** và **`P/E = 6.06x`** đang ở **vùng đáy định giá lịch sử** — rẻ hơn rõ rệt so với năng lực sinh lời thực tế (dù thị trường vẫn chiết khấu do `NPL 3.12%` và `LDR 152.9%`).
- **Chính sách cổ tức & sự kiện vốn (`corporate_events`):**
  - **`2026-09-24`:** Trả cổ tức bằng cổ phiếu tỷ lệ **26.04%** *(GDKHQ — nâng vốn lên 10 tỷ CP, cần điều chỉnh khi đọc MA50–200 và Volume Profile 120D/250D)*.
  - **`2026-05-15`:** Cổ tức tiền mặt FY2025 **500 VND/CP** (tương tự `2025-05-15` **500 VND/CP**; giai đoạn FY2022–2023 trả **1,000 VND/CP**).
  - Các đợt tăng vốn lịch sử: phát hành riêng lẻ (`2023-10-20`), cổ phiếu thưởng **50.0%** (`2022-09-28`), cổ tức CP **62.15%** (`2021-10-07`).
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **50 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **490.38 triệu CP** (~**10,167.8 tỷ VND**), tỷ trọng TB **5.06%** (cao nhất **13.42%**) — quy mô giá trị nắm giữ tổ chức cực lớn.
  - Danh sách tiêu biểu: `VEIL`, `FUEVFVND`, `E1VFVN30`, `FUBON FTSE VN`, `DCDS`, `VCBF-BCF`, `TCFIN`, `BVFED`, `KIMVGF`, `SSIEF`.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `VPB` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **18,900** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (chưa ĐC) | 20,233 / 21,943 / 23,800 / 25,238 | 1,667 / 1,706 / 1,741 / 1,771 | *Lưu ý: `MA50–MA200` chưa ĐC bị nhiễu bởi chia CP 26.04% `2026-09-24`* |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 20,042 / 21,702 / 21,575 / 21,253 | 1,659 / 1,700 / 1,740 / 1,768 | Dưới cả 4 đường MA ĐC: `MA20` **-5.70%**, `MA50` **-12.91%**, `MA100` **-12.40%**, `MA200` **-11.07%** |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 24,950 / 18,630 | 1,933 / 1,586 | Drawdown **-24.25%** từ đỉnh 52W, cách đáy 52W **+1.45%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **28.05** | 59.37 | **Quá bán ngắn hạn (tính đến `2026-12-21`)** |
| `ATR(14)` / Biến động 1 năm | **454 VND (2.40%)** / **30.64%** | 23 pts (1.41%) / 19.61% | Biến động trung bình của nhóm ngân hàng vốn hóa lớn |
| Lợi suất `1W` / `1M` / `3M` | -1.24% / -8.06% / -10.83% | -0.86% / -4.57% / -9.06% | Yếu hơn VNINDEX 1M (-3.49%) và 3M (-1.77%) |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | -8.38% / -15.37% / -14.17% / +36.62% | -12.88% / -9.29% / -3.60% / +45.28% | **Khỏe hơn VNINDEX ở 6M (+3.12%)**, YTD & 1Y yếu hơn (-3.6% / -6.7%) |
| Dòng tiền khối ngoại **`20D`** / `60D` / `1Y` | **-38.42** / -1,261.53 / -4,387.14 tỷ | -14,462 / -44,341 / -135,231 tỷ | **Đà bán ròng ngoại đã thu hẹp cực mạnh trong 20 phiên qua** |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-21`)

*Ghi chú: Dữ liệu OHLCV đã điều chỉnh theo sự kiện cổ tức CP 26.04% (`2026-09-24`) khi đưa vào `VolumeProfileCalculator(num_bins=50, value_area_pct=0.70)` trên `market_prices_daily` tại `as_of_date = 2026-12-21`.*

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 19,505 | **20,050** | 23,377 | `19,747–20,473` (23.59%); `22,772–23,498` (22.48%); `24,224–24,466` (5.63%) | `20,715–21,441` (4.15%); `24,587–24,950` (1.83%); `18,900–19,626` (1.74%) | Hai vùng cân bằng rõ: `19.7k–20.5k` (nay thành cản gần) và `22.8k–23.5k` |
| **120D** | 20,231 | **21,865** | 24,103 | `21,441–22,288` (29.05%); `19,626–20,352` (22.05%) | `18,900–19,384` (1.54%); `24,466–24,950` (1.49%); `21,078–21,199` (0.70%) | Cung kẹp 6 tháng hội tụ tại `21.4k–22.3k` (>29% KL) |
| **250D** | 20,274 | **21,727** | 23,054 | `21,285–22,296` (34.62%); `19,894–20,274` (8.83%); `20,779–21,032` (6.23%) | `23,560–24,950` (6.25%); `18,630–19,389` (1.70%) | Nền giá vốn lớn nhất 1 năm `21.3k–22.3k` (34.62% KL) |
| **500D** | 12,250 | **14,321** | 22,793 | `19,780–23,546` (45.36%); `13,756–14,885` (17.98%) | `16,392–19,027` (4.02%); `26,934–30,323` (2.83%); `15,262–16,015` (1.68%) | Vẫn nằm trong `VAL–VAH 500D`; dưới `19.0k` là khoảng trống `LVN` `16.4k–19.0k` |

**Nhận xét Volume Profile:** Tại giá đóng cửa snapshot **`18,900 VND`** (`2026-12-21`), VPB đã **thủng `VAL` của `60D` (`19,505`), `120D` (`20,231`) và `250D` (`20,274`)**, dù vẫn nằm trong vùng giá trị dài hạn `500D` (`12,250–22,793`). Cần đặc biệt lưu ý **vùng `LVN` mỏng ngay phía dưới `18,630–19,389` (250D) và `16,392–19,027` (500D)** — nếu thủng dứt khoát đáy 52W `18,630`, cổ phiếu rất dễ trượt giá nhanh. Ở chiều hồi phục, vùng **`19,747–20,473`** (`HVN/POC 60D`) và **`21,285–22,296`** (`HVN/POC 120D–250D`) là hai lớp kháng cự chính.

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-08` → `2026-12-21`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (tr CP) | GTGD (tỷ) | Khối ngoại ròng (tỷ) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `2026-12-08` | 20,200 | 20,300 | 19,700 | **19,700** | 32.86 | 330.34 | -21.37 |
| `2026-12-09` | 19,700 | 20,200 | **19,400** | **20,200** | 18.52 | 333.17 | **+38.65** |
| `2026-12-10` | 20,000 | 20,200 | 19,950 | 20,050 | 5.55 | 111.41 | -12.46 |
| `2026-12-11` | 19,800 | 20,100 | 19,750 | 19,800 | 8.28 | 132.09 | +8.45 |
| `2026-12-14` | 19,900 | 20,200 | 19,850 | 19,950 | 6.28 | 106.91 | +12.28 |
| `2026-12-15` | 19,850 | 20,200 | 19,800 | 20,200 | 23.84 | 170.52 | **+30.41** |
| `2026-12-16` | 20,000 | 20,150 | 19,900 | **19,950** | 13.09 | 176.51 | -18.28 |
| `2026-12-17` | 20,000 | 20,050 | 19,850 | 19,950 | 8.93 | 175.63 | -10.70 |
| `2026-12-18` | 20,000 | 20,050 | 19,750 | 19,750 | 13.19 | 138.58 | +1.85 |
| `2026-12-21` | 19,750 | 19,800 | 18,900 | **18,900** | 13.09 | 243.28 | -7.21 |

- **VSA & Dòng tiền:** Điểm tích cực nhất của VPB là **khối ngoại mua ròng `+21.63 tỷ` trong 10 phiên** (duy trì được vị thế dương trái ngược hẳn `TCB` `-199.01 tỷ`). Hai phiên gom nổi bật là **`12-09` (`+38.65 tỷ`, nến Spring rút chân từ `19,400` lên `20,200`)** và **`12-15` (`+30.41 tỷ`, đóng `20,200`)**. Sang phiên gãy nền **`2026-12-21`**, VPB bị bán thủng mốc `19,400` về đóng cửa đúng đáy phiên **`18,900 VND`** (`-4.30%`, `GTGD 243.28 tỷ`), kéo `RSI(14)` về quá bán **`28.05`** — nhưng khối ngoại **chỉ bán ròng nhẹ `-7.21 tỷ`**, cho thấy áp lực bán chủ yếu đến từ khối nội. Cần theo dõi kỹ phản ứng giữ đáy 52W `18,630` và tín hiệu hấp thụ cung trước khi gia tăng.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`19,400 – 20,000`** (đáy 52W `19,400` + HVN 60D `19,833–20,265`).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`21,900 – 23,300`** (`MA50` `21,943` + cụm `MA100/200` điều chỉnh + `POC 60D` `22,860–23,293`). Vượt `22,000` kèm `KL > 20–25 triệu CP` xác nhận thoát nền đáy.
- **Mục tiêu trung hạn (Target):** **`23,300 – 24,200`** (cận trên cụm HVN 60D & cung quy đổi 120D).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát đáy `Spring` **`19,400`** kèm khối lượng bán lớn (>25 triệu CP).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) **`LDR` thuần rất cao (`152.85%`)** do phụ thuộc mạnh nguồn vốn bán buôn/GTCG, tạo rủi ro chi phí vốn nếu lãi suất huy động tiếp tục đi lên (`COF` đã tăng lên `5.60%`, `CASA` chỉ `13.61%`); (ii) `NPL` tuy cải thiện tốt nhưng vẫn ở mức **`3.12%`** và bộ đệm **`LLR = 53.99%`** mỏng hơn hẳn `ACB`/`TCB`/`MBB`; (iii) `Credit Cost` còn cao (`2.58%`) và lợi ích CĐTS (`MI`) lớn nhất nhóm (`6.56%` VCSH).
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN GIỮ TRONG `CORE` (`10%` sleeve Core / `4%` toàn quỹ)**. Định giá **`P/B (ex-MI) = 1.01x` và `P/E = 6.06x` rẻ nhất nhóm Bank Core về `P/B`** trong khi lợi nhuận đang tăng tốc mạnh mẽ (**+30% TTM vs FY2025**) và khối ngoại đã ngừng xả ròng — biên an toàn hấp dẫn để nắm giữ và tái cân bằng kỷ luật theo `CORE_DIAMOND10_HPG_EW`.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/B (ex-MI) 1.01x`, `P/E (ex-MI) 6.06x` (giá `18,900`) | **Active (`CORE`)** | Đồng bộ chuẩn giá đóng cửa `2026-12-21`, `% MA`, `RSI(14)`, `ATR(14)` và bảng VSA 10 phiên; lưu ý chia CP 26.04% `2026-09-24` và `MI = 6.56%`; theo dõi `LDR` và `NPL` Q4/2026 |
