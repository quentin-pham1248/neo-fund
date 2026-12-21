# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — GMD

> **Mã cổ phiếu:** `GMD` — Công ty Cổ phần Gemadept (Gemadept Group Corporation)
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Cảng biển & Logistics)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025, Q4/2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-16` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-16`) | **49,600 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **649.34 triệu CP** | `raw_json->'statistics'->>'numberOfSharesMktCap'` *(sau CP thưởng 50% `2026-10-07` + ESOP 1.5%)* |
| Vốn hóa ước tính tại `2026-12-16` | **32,207.3 tỷ VND** | `49,600 × 649.34M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **7,048.6 / 2,694.5 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isa3`, `isa22`) |
| `P/E` (**ex-MI**) / `P/B` (**ex-MI**) | **11.95x / 2.27x** | EPS TTM (ex-MI) **4,150 VND**; BVPS (ex-MI) Q3/2026 **21,858 VND** (`bsa210` = 2,115.2 tỷ, 12.97% VCSH) |
| `EV/EBITDA` (Vietcap Q3/2026 / ước tính lại) | **16.08x / 13.31x** | `statistics.evToEbitda`; tính lại = (vốn hóa − tiền ròng) / EBITDA TTM 2,218.1 tỷ |
| Thanh khoản TB 20 phiên / 60 phiên | **93.91 / 100.02 tỷ VND/phiên** | `market_prices_daily.total_match_value` (đạt chuẩn ≥ 10–20 tỷ) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **22 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` |

**Luận điểm cốt lõi:**
GMD là cổ phiếu **dẫn đầu về hiệu suất giá trong rổ Core** (**`+25.50% YTD`**, **`+31.99% 1Y`** theo giá điều chỉnh, so với VNINDEX `-7.11% YTD` / `-2.43% 1Y`), kèm doanh thu TTM lập đỉnh mới (**7,048.6 tỷ**, +18.3% so với FY2025), LNST CĐ mẹ TTM **2,694.5 tỷ** (+53.5% so với FY2025) và bảng cân đối **tiền ròng dương +2,695.0 tỷ** (`D/E = 0.37x`, `Vay có lãi / VCSH = 0.16x`). Tuy nhiên, **chất lượng lợi nhuận TTM cần thận trọng**: riêng Q2/2026 LNST CĐ mẹ đạt **1,124.2 tỷ (41.7% LNST TTM)** với biên ròng quý 73%, trong khi Q3/2026 chỉ **443.9 tỷ (-60.5% QoQ)** và **biên gộp quý rơi về 31.77%** (so với 52.47% ở Q2). Định giá `P/E (ex-MI) 11.95x` thấp hơn trung bình FY2021–25 (17.28x) nhưng `P/B (ex-MI) 2.27x` và `EV/EBITDA 16.08x` đã **ngang/cao hơn** vùng lịch sử → GMD là cổ phiếu *chất lượng, đã được thị trường trả giá*, phù hợp **giữ và gom nhịp điều chỉnh** thay vì đuổi giá.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 3,206.3 | 3,898.2 | 3,845.8 | 4,832.0 | 5,956.0 | 1,624.9 | 1,452.4 | 1,761.6 | 2,209.8 | **7,048.6** |
| Lợi nhuận gộp (`isa5`) | 1,141.8 | 1,718.1 | 1,778.0 | 2,135.5 | 2,739.5 | 789.6 | 636.5 | 924.3 | 702.0 | **3,052.4** |
| EBIT (`statistics.ebit`) | 692.9 | 1,051.4 | 1,116.5 | 1,313.4 | 1,647.0 | 1,647.0* | 1,683.9* | 1,733.0* | 1,701.4* | **1,701.4** |
| EBITDA (`statistics.ebitda`) | 1,072.4 | 1,444.6 | 1,512.9 | 1,719.0 | 2,062.2 | 2,062.2* | 2,128.8* | 2,209.3* | 2,218.1* | **2,218.1** |
| Chi phí lãi vay (`isa8`) | -119.3 | -130.8 | -135.0 | -139.5 | -112.6 | -39.0 | -40.9 | -40.5 | -51.4 | **-171.7** |
| LNST hợp nhất (`isa20`) | 720.6 | 1,161.3 | 2,533.9 | 1,923.6 | 2,302.5 | 738.3 | 650.2 | 1,288.4 | 586.3 | **3,263.2** |
| Lợi ích CĐTS (`isa21`) | 108.4 | 167.4 | 283.4 | 468.1 | 546.9 | 146.1 | 116.0 | 164.2 | 142.4 | **568.7** |
| LNST CĐ mẹ (`isa22`) | 612.2 | 993.9 | 2,250.6 | 1,455.5 | 1,755.6 | 592.2 | 534.2 | 1,124.2 | 443.9 | **2,694.5** |

*\*Ghi chú kiểm chứng: Với các kỳ quý, `ebit`/`ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (RATIO_TTM)**; các dòng `isa*` là số riêng của quý. TTM theo `ttm_summary.json` (DT 7,048.6; LNST CĐ mẹ 2,694.5; LNTT 3,726.2).*

**Nhận xét tăng trưởng:**
- **Doanh thu tăng 3 trong 4 năm gần nhất:** +21.6% (FY2022), **-1.3%** (FY2023), +25.6% (FY2024), +23.3% (FY2025). Doanh thu FY2025 gấp **1.86 lần** FY2021; TTM Q3/2026 đạt 7,048.6 tỷ (+18.3% so với FY2025, gấp 2.2 lần FY2021).
- **LNST CĐ mẹ biến động mạnh do khoản bất thường:** FY2023 đạt đỉnh 2,250.6 tỷ (+126.4% YoY, gắn với thoái vốn cảng Nam Hải Đình Vũ theo ghi nhận ở báo cáo kỳ trước) rồi giảm -35.3% (FY2024: 1,455.5 tỷ) trước khi hồi phục +20.6% (FY2025: 1,755.6 tỷ). `EBIT` tăng đều hơn nhiều: +51.7% / +6.2% / +17.6% / +25.4% (FY2022–25).
- **9T/2026 so với 9T/2025 (= FY2025 − Q4/2025):** DT **5,423.8 vs 4,331.1 tỷ (+25.2%)**; LN gộp 2,262.8 vs 1,949.9 tỷ (+16.0%); LNST hợp nhất 2,524.9 vs 1,564.2 tỷ (+61.4%); **LNST CĐ mẹ 2,102.3 vs 1,163.4 tỷ (+80.7%)**.
- **QoQ 2026:** Q1 DT -10.6% (mùa vụ sau Q4/2025), Q2 **+21.3%**, Q3 **+25.4%** (kỷ lục 2,209.8 tỷ) — song LN gộp Q3 lại giảm **-24.1% QoQ** (924.3 → 702.0 tỷ) và LNST CĐ mẹ **-60.5% QoQ** (1,124.2 → 443.9 tỷ). Dòng "doanh thu tăng, lợi nhuận gộp giảm" cho thấy cơ cấu doanh thu Q3 nghiêng về mảng biên thấp hơn (giả thuyết: logistics/vận tải so với khai thác cảng — *cần xác minh bằng thuyết minh BCTC*), trong khi Q2 có khả năng chứa khoản thu nhập tài chính/liên doanh liên kết không lặp lại.
- **`EBIT` TTM (1,701.4 tỷ) thấp hơn LNTT TTM (3,726.2 tỷ) ~2,024.8 tỷ:** hơn một nửa lợi nhuận trước thuế đến từ thu nhập ngoài `EBIT` (liên doanh/liên kết như Gemalink, thu nhập tài chính, khoản bất thường) — cần theo dõi tính bền vững.

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 35.61% | 44.07% | 46.23% | 44.19% | 45.99% | 45.90% | 47.14% | **43.31%** |
| Biên EBIT (`ebitMargin`) | 21.61% | 26.97% | 29.03% | 27.18% | 27.65% | 27.46% | 27.08% | **24.14%** |
| Biên ròng (`afterTaxProfitMargin`) | 22.47% | 29.79% | 65.89% | 39.81% | 38.66% | 39.55% | 48.59% | **46.30%** |
| `ROE` | 8.98% | 15.01% | 29.03% | 13.89% | 13.76% | 14.64% | 19.34% | **19.69%** |
| `ROA` | 5.95% | 8.37% | 16.94% | 9.23% | 9.28% | 9.63% | 12.74% | **12.89%** |
| `ROIC` | 7.73% | 10.54% | 9.55% | 8.24% | 9.52% | 9.37% | 9.58% | **8.98%** |
| `DSO` (ngày thu tiền) | 44.3 | 45.8 | 53.5 | 44.7 | 39.0 | 40.8 | 41.9 | **40.2** |
| `DIO` (ngày tồn kho) | 12.9 | 12.7 | 13.3 | 10.3 | 10.0 | 10.3 | 11.6 | **11.4** |
| `DPO` (ngày trả tiền) | 65.3 | 102.0 | 119.7 | 68.0 | 66.5 | 73.5 | 77.0 | **69.1** |
| Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`) | -8.1 | -43.6 | -53.0 | -13.0 | -17.6 | -22.4 | -23.6 | **-17.6** |

*Các chỉ số quý (Q1–Q3/2026) của Vietcap là số TTM. Chu kỳ tiền mặt được tính chuẩn lại theo công thức **`CCC = DSO + DIO − DPO`** (thay cho trường `statistics.cashCycle` của Vietcap vốn ghi nhận cao bất thường, ví dụ Q3/2026 là `162.2` ngày). `CCC` **âm** cho thấy GMD được nhà cung cấp tài trợ vốn lưu động.*

**Nhận xét:**
- **Biên gộp TTM 43.31% — rất cao so với doanh nghiệp logistics/cảng thông thường** nhưng đã giảm 2.68 điểm % so với FY2025 (45.99%). Biên gộp riêng quý (`isa5 / isa3`): Q4/2025 **48.59%**, Q1/2026 43.82%, Q2/2026 **52.47%**, Q3/2026 **31.77%** → dao động rất rộng, khẳng định cơ cấu doanh thu/khoản mục bất thường thay đổi theo quý; biên EBIT TTM giảm từ 27.65% → **24.14%**.
- **`ROE` TTM 19.69%** (FY2024–25 chỉ ~13.8%) *bị thổi phồng bởi Q2/2026* (LNST CĐ mẹ 1,124.2 tỷ); với LNST "chuẩn hóa" ~490 tỷ/quý, `ROE` bền vững nhiều khả năng ở vùng **14–15%**. `ROIC` đi ngang **8.98%** — thấp hơn `ROE` đáng kể do phần lớn lợi nhuận đến từ liên doanh/liên kết và tài chính, không nằm trong vốn đầu tư hoạt động.
- **Vốn lưu động kỷ luật:** `DSO` giảm từ 53.5 (FY2023) về **40.2 ngày**, `DIO` ~11 ngày, `DPO` 69.1 ngày (giảm từ đỉnh 119.7 ngày FY2023) — nghĩa vụ trả nhà cung cấp được siết lại nhưng vẫn thuận lợi cho dòng tiền.

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 10,731.2 | 13,030.7 | 13,546.0 | 17,997.9 | 19,826.4 | **22,370.3** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 7,044.6 | 7,947.8 | 9,732.4 | 13,771.9 | 14,918.3 | **16,308.2** |
| Lợi ích CĐ không kiểm soát (`bsa210`) | 725.7 | 1,021.7 | 1,151.9 | 1,390.0 | 1,778.4 | **2,115.2** |
| **VCSH cổ đông công ty mẹ (`bsa78 - bsa210`)** | 6,318.9 | 6,926.1 | 8,580.5 | 12,381.9 | 13,139.9 | **14,193.0** |
| Tiền + Đầu tư ngắn hạn (`bsa2+bsa5`) | 689.2 | 1,446.6 | 1,830.5 | 4,985.5 | 4,360.9 | **5,330.9** |
| Tổng nợ vay (`bsa56+bsa71`) | 1,921.7 | 2,029.6 | 1,963.7 | 2,167.4 | 2,389.2 | **2,635.9** |
| **Nợ vay ròng (Net Debt; âm = tiền ròng)** | 1,232.5 | 583.0 | 133.2 | -2,818.1 | -1,971.7 | **-2,695.0** |
| XDCB dở dang (`CIP`, `bsa188`) | 1,746.6 | 2,790.2 | 1,759.3 | 1,718.1 | 1,269.9 | **1,390.4** |
| `D/E` (tổng nợ phải trả/VCSH) | 0.52x | 0.64x | 0.39x | 0.31x | 0.33x | **0.37x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 0.27x | 0.26x | 0.20x | 0.16x | 0.16x | **0.16x** |
| Thanh toán hiện hành / nhanh | 0.75 / 0.67 | 0.82 / 0.71 | 1.76 / 1.42 | 3.18 / 2.49 | 2.65 / 1.29† | **2.38 / 2.33†** |
| `CFO` (`cfa18`) | 964.8 | 2,299.2 | -2.9 | 1,526.8 | 2,142.0 | **2,055.5 (TTM)** |
| `Capex` (`cfa19`) | -586.2 | -1,365.7 | -1,177.2 | -1,479.9 | -1,676.1 | **-1,254.9 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | +378.6 | +933.5 | -1,180.1 | +46.9 | +465.9 | **+800.6 (TTM)** |
| **Khả năng trả lãi (`ICR = EBIT / abs(Lãi vay)`)** | 5.81x | 8.04x | 8.27x | 9.42x | 14.63x | **9.91x (TTM)** |

*†Hệ số thanh toán nhanh FY2025 (1.29) và kỳ quý (Q1–Q3/2026: 2.93 / 2.38 / 2.33) dùng định nghĩa Vietcap khác nhau — không so sánh trực tiếp. `CFO`/`Capex` Q3/2026 là tổng Q4/2025 → Q3/2026 (quý riêng 2026: `CFO` 392.9 / 632.4 / 496.8; `Capex` -258.3 / -34.1 / -658.5 tỷ).*

**Điểm nhấn quan trọng:**
1. **Chuyển từ nợ ròng sang tiền ròng:** nợ ròng +1,232.5 tỷ (FY2021) → **tiền ròng 2,695.0 tỷ (Q3/2026)** ≈ **4,150 VND/CP** (**8.4% vốn hóa**). Bước nhảy lớn nhất ở FY2024 (tiền & ĐTNH 1,830.5 → 4,985.5 tỷ, VCSH +4,039.5 tỷ nhờ **phát hành quyền mua 33.3% `2024-10-22`**), sau đó duy trì tiền ròng ổn định. `D/E` 0.37x và `ICR` 9.91x (cao nhất FY2025 14.63x) cho thấy rủi ro tài chính rất thấp.
2. **Chất lượng dòng tiền tốt hơn mức "đủ dùng":** `CFO / LNST CĐ mẹ` TTM = **0.76x** (FY2021–25: 1.58x / 2.31x / -0.00x / 1.05x / 1.22x). Hệ số thấp là do LNST TTM chứa các khoản không bằng tiền (Q2/2026); `CFO` TTM 2,055.5 tỷ vẫn là mức cao nhất trong 6 kỳ (so với 2,142.0 tỷ FY2025). `FCF` TTM **+800.6 tỷ**, đảo chiều tích cực so với FY2023 (-1,180.1 tỷ) và FY2024 (+46.9 tỷ).
3. **Chu kỳ Capex đã qua đỉnh nhưng đang khởi động lại:** `CIP` giảm từ đỉnh 2,790.2 tỷ (FY2022) → 1,269.9 tỷ (FY2025) rồi tăng lại **1,390.4 tỷ (Q3/2026, +18.0% so với Q2: 1,177.8 tỷ)**; Capex quý Q3/2026 **-658.5 tỷ** cao gấp 19 lần Q2 (-34.1 tỷ) → dấu hiệu giải ngân đợt dự án mới, cần theo dõi tiến độ và hiệu suất sinh lời.
4. **Chính sách cổ tức & phát hành** (`corporate_events`): tiền mặt đều **2,000–2,200 VND/CP** (gần nhất `2,200 VND`, GDKHQ `2026-05-21`) + ESOP 1.5% (`2026-07-31`) + **thưởng 50% (`2026-10-07`)**; chi tiết ở mục 2.4.

### 2.4. Định giá (Loại trừ Lợi ích CĐ thiểu số — ex-MI), Sự kiện Doanh nghiệp & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = (592.2 + 534.2 + 1,124.2 + 443.9) / 649.34M` = **4,150 VND** → `P/E (ex-MI) = 49,600 / 4,150 =` **11.95x** *(cộng cả `isa21` TTM = 568.7 tỷ: EPS 5,025 VND, P/E 9.87x)*.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares = (16,308.2 - 2,115.2) / 649.34M` = **21,858 VND** → `P/B (ex-MI) = 49,600 / 21,858 =` **2.27x** *(gộp CĐTS: BVPS 25,115 VND, P/B 1.97x; `bsa210` = **2,115.2 tỷ**, chiếm **12.97%** VCSH — bỏ qua loại trừ sẽ đánh giá thấp P/B gần 13%)*.
  - **Kịch bản chuẩn hóa (giả định phân tích, không phải số liệu Supabase):** thay LNST CĐ mẹ Q2/2026 bằng trung bình Q1 & Q3 (~489.1 tỷ) → EPS TTM ≈ **3,172 VND** → `P/E (ex-MI)` ≈ **15.6x** (cao hơn đáng kể mức 11.95x "bề mặt").
- **So sánh lịch sử định giá (Vietcap `statistics`):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | Min–Max / TB FY2021–25 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `P/E` Vietcap | 23.75x | 22.70x | 9.39x | 18.58x | 11.99x | 17.80x | 17.39x | 13.27x | **11.79x** | 9.39x–23.75x / 17.28x |
| `P/B` Vietcap | 2.17x | 3.07x | 2.32x | 2.04x | 1.60x | 2.41x | 2.42x | 2.50x | **2.26x** | 1.60x–3.07x / 2.24x |
| `EV/EBITDA` Vietcap | 13.96x | 15.17x | 13.51x | 13.65x | 10.58x | 16.26x | 16.65x | 16.79x | **16.08x** | 10.58x–15.17x / 13.37x |

  - `P/E (ex-MI) 11.95x` thấp hơn trung bình FY2021–FY2025 (**17.28x**) khoảng **31%** (khớp Vietcap Q3/2026 `11.79x`) *nhưng* kịch bản chuẩn hóa ~15.6x gần với vùng trung bình → **không phải cổ phiếu "rẻ" tuyệt đối**. `P/B (ex-MI) 2.27x` **ngang trung bình 5 năm** (2.24x) với `ROE` TTM 19.69% (bền vững ~14–15%) — hợp lý, không chiết khấu.
  - `EV/EBITDA`: Vietcap Q3/2026 **16.08x**, **cao hơn đỉnh FY2021–25 (15.17x)**; ước tính lại ở giá 49,600 (EV = vốn hóa 32,207.3 − tiền ròng 2,695.0 = 29,512.3 tỷ; EBITDA TTM 2,218.1 tỷ) = **13.31x** (14.26x nếu cộng `bsa210`). *Lưu ý: số FY của Vietcap tính trên số CP/giá tại thời điểm báo cáo (trước CP thưởng 50%); số quý 2026 đã điều chỉnh hồi tố — dùng số quý và số tự tính để so sánh hiện tại.*
- **Sự kiện doanh nghiệp (`corporate_events`, 2021 → 2026):**

| Năm | Cổ tức tiền mặt (VND/CP, ngày GDKHQ) | Cổ phiếu thưởng / quyền mua | ESOP / CBCNV |
| :---: | :--- | :--- | :--- |
| 2021 | 1,200 (`2021-08-13`, năm 2020) | — | — |
| 2022 | 1,200 (`2022-10-07`, năm 2021) | — | — |
| 2023 | 2,000 (`2023-09-21`, năm 2022) | — | `2023-08-28` |
| 2024 | 2,200 (`2024-07-15`, năm 2023) | Quyền mua **33.3%** (`2024-10-22`) | `2024-04-03` |
| 2025 | 2,000 (`2025-07-09`, năm 2024) | — | 1.5% (`2025-03-03`); 1.5% (`2025-10-02`) |
| 2026 | 2,200 (`2026-05-21`, năm 2025) | **Thưởng 50% (`2026-10-07`)** | 1.5% (`2026-07-31`) |

  - **Tác động kỹ thuật của GDKHQ thưởng 50% (`2026-10-07`) — bắt buộc đọc cùng mọi chỉ báo giá:** giá tham chiếu chia 1.5 (**-33.3% cơ học**); `market_prices_daily` lưu giá **chưa điều chỉnh**, vì vậy `MA100` (64,462), `MA200` (70,187), **đỉnh 52 tuần 89,500**, Volume Profile **120D/250D** và nửa đầu cửa sổ 60D đều chứa giá *trước* chia. Quy đổi gần đúng (÷1.5): đỉnh 52W ≈ **59,667** → drawdown thực chất ≈ **-16.9%** (thay vì -44.58%). `MA20` (49,438) và `MA50` (51,923, cửa sổ bắt đầu ≈ ngày GDKHQ) tương đối sạch. Các lợi suất `1M…3Y` dùng giá điều chỉnh (`adj_c`) nên **không** bị nhiễu.
  - Cổ tức tiền mặt 2,200 VND (`2026-05-21`) ≈ **2.96%** giá quy đổi (2,200 / (49,600 × 1.5)); số CP tăng 426.50M → **649.34M** (×1.5225) từ Q2/2026.
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **22 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **61.31 triệu CP** (~**3,110.0 tỷ VND**), tỷ trọng TB **7.75%** (cao nhất **14.46%**) — cao nhất rổ Core về tỷ trọng TB.
  - Danh sách: `ABEF`, `AHF-AVOF`, `DCDS`, `DFVN-CAF`, `FUEABVND`, `FUEBFVND`, `FUEDCMID`, `FUEKIVND`, `FUEMAVND`, `FUEMITEC`, `FUETPVND`, `FUEVCDIV`, `FUEVFVND`, `NTPPF`, `PRINCIPAL VNEQ-A`, `TCSME`, `UVDIF`, `UVEEF`, `UVEF`, `VINACAPITAL-VOF`, `VINACAPITAL-VVF`, `VNH` — gồm cả nhóm quỹ ETF và nhiều quỹ chủ động (`UpVF`, `VinaCapital`), cho thấy sự đồng thuận ở cả hai phía.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-16`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `GMD` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-16`) | **49,600** | 1,657.60 | — |
| `MA20` / `MA50` / `MA100` / `MA200` | 49,438 / 51,923 / 64,462 / 70,187 | 1,667 / 1,706 / 1,741 / 1,771 | GMD **trên `MA20` (+0.33%)**, dưới `MA50` -4.47%; `MA100` -23.05%, `MA200` -29.33% *(bị nhiễu bởi CP thưởng 50%)* |
| Đỉnh / Đáy 52 tuần | 89,500 / 46,950 | 1,933 / 1,586 | Drawdown hiển thị **-44.58%** (≈ **-16.9%** sau quy đổi ÷1.5); đáy 46,950 là giá thực sau chia |
| `RSI(14)` (SMA) | **55.03** | 59.37 | Trung tính, cân bằng |
| `ATR(14)` / Biến động 1 năm | **1,304 VND (2.63%)** / **33.60%** | 23 pts (1.41%) / 19.61% | Biến động gấp ~1.7x thị trường |
| Lợi suất `1W` / `1M` / `3M` | **+1.22% / -6.94% / -2.88%** | -0.86% / -4.57% / -9.06% | 1W +2.08 pt, 3M **+6.18 pt**; kém 1M (-2.37 pt) |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | -5.59% / **+25.50%** / **+31.99%** / +35.48% | -8.23% / -7.11% / -2.43% / +47.42% | **Dẫn đầu rổ Core:** YTD **+32.61 pt**, 1Y **+34.42 pt**; kém VNINDEX 3Y (-11.94 pt) |
| Thanh khoản TB `20D` / `60D` (KL; GT) | 3.02M CP; 93.91 tỷ / 3.05M CP; 100.02 tỷ | 646.5M / 674.1M CP | GT 20D ≈ 94% của 60D; KL cột `volume` gồm giao dịch thỏa thuận (xem 3.3) |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` | **-24.33 / -597.25 / -1,087.77 tỷ** | -14,462 / -44,341 / -135,231 tỷ | Bán ròng nhẹ 20D; áp lực bán chủ yếu rơi vào 40 phiên trước; 9 phiên gần nhất mua ròng +127.6 tỷ |

### 3.2. Bản đồ Volume Profile (tính trực tiếp từ `market_prices_daily`, 20 mức giá)

*Lưu ý: Volume Profile dựa trên giá **chưa điều chỉnh**; cột "quy đổi" là ước tính chia 1.5 cho các bin trước `2026-10-07`. Phiên 60D bắt đầu ≈ `2026-09-21` nên chỉ ~11 phiên đầu là pre-split.*

| Khung nhìn | `POC` (tâm vùng khối lượng lớn nhất) | Top cụm `HVN` chính (% KL giao dịch) | Ý nghĩa cung–cầu |
| :--- | :---: | :--- | :--- |
| **60 phiên** | **48,563 – 50,175** (26.39%) | 53,400–55,013 (23.67%); 51,788–53,400 (16.90%); 50,175–51,788 (12.37%); 77,588–79,200 (6.54%, pre-split ≈ 51.7–52.8k) | Cụm 48.6–55.0k chiếm **79.3%** KL 60D → thị trường đã tái lập vùng cân bằng sau chia; giá 49,600 nằm **ngay tại POC**; cản kế tiếp 53.4–55.0k (23.67%) |
| **120 phiên** | **76,743 – 78,495** (16.69%) *(quy đổi ≈ 51.2–52.3k)* | 48,703–50,455 (14.35%); 50,455–52,208 (13.11%); 74,990–76,743 (11.96%, quy đổi ≈ 50.0–51.2k); 53,960–55,713 (11.04%) | Sau quy đổi, hai nửa pre/post-split **hội tụ ở 48.7–52.3k (~56% KL)** → vùng pivot trung hạn; 53.9–55.7k là vùng cản tiếp theo |
| **250 phiên (1Y)** | **76,735 – 78,863** (16.78%) *(quy đổi ≈ 51.2–52.6k)* | 74,608–76,735 (11.39%, ≈ 49.7–51.2k); 72,480–74,608 (10.30%, ≈ 48.3–49.7k); 53,333–55,460 (7.98%); 49,078–51,205 (7.35%) | Các bin cũ 72.5–78.9k (38.47%) tương đương ≈ **48.3–52.6k** sau quy đổi — trùng với vùng giá hiện tại; không có "cung kẹp" cao hơn giá, ngoài cụm 53.3–55.5k |

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-03` → `2026-12-16`)

| Ngày | Open | High | Low | Close | KL (CP)‡ | GT khớp (tỷ) | Khối ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-03` | 47,900 | 48,500 | 47,500 | 47,700 | 1,591,221 | 48.93 | +25.82 |
| `2026-12-04` | 47,900 | 48,800 | 47,300 | 48,450 | 2,396,421 | 40.14 | +18.83 |
| `2026-12-07` | 47,900 | 49,200 | 47,900 | 49,050 | 982,653 | 37.82 | +21.43 |
| `2026-12-08` | 49,200 | 49,200 | 47,900 | 48,500 | 1,135,530 | 42.76 | -4.27 |
| `2026-12-09` | 48,500 | 49,400 | 47,350 | 49,000 | 1,765,270 | 85.54 | +3.40 |
| `2026-12-10` | 49,100 | 49,100 | 48,500 | 49,000 | 3,643,428 | 28.69 | +9.88 |
| `2026-12-11` | 48,450 | 48,800 | 48,000 | 48,000 | 680,205 | 28.02 | +5.91 |
| `2026-12-14` | 48,800 | 49,050 | 48,200 | 48,700 | 4,387,948 | 39.52 | +29.29 |
| `2026-12-15` | 48,900 | 49,350 | 48,700 | 49,350 | 7,940,115 | 43.25 | +17.26 |
| `2026-12-16` | 49,400 | 49,800 | 49,000 | 49,600 | 908,000 | *chưa đồng bộ* | *chưa đồng bộ* |

*‡Cột KL (`volume`) có thể gồm giao dịch thỏa thuận; so với GT khớp lệnh (`total_match_value`) chênh rất lớn vào `12-10`, `12-14`, `12-15`: ví dụ `12-15` KL 7.94M CP nhưng GT khớp chỉ 43.25 tỷ (≈ 0.88M CP ở giá ~49,350) → ước tính ~7.06M CP (~348 tỷ) khả năng là giao dịch thỏa thuận (cần xác minh). VSA dưới đây ưu tiên GT khớp lệnh.*

- **Giá tích lũy hẹp, đi lên chậm:** từ 47,700 (`12-03`) lên **49,600** (`12-16`, +3.98%); biên độ mỗi phiên chỉ 600–2,050 VND, dao động trong vùng **47,300 – 49,800** — đúng khối POC 60D (48,563–50,175).
- **Phiên `12-09` — Spring/Shakeout thành công:** quét xuống **47,350** (-2.4% so với đóng cửa trước 48,500) rồi đóng **49,000** (80.5% biên độ), GT khớp **85.54 tỷ (gấp 2.0x TB 9 phiên 43.9 tỷ)**, khối ngoại +3.4 tỷ → cung giá thấp bị hấp thụ mạnh, tạo nền cho nhịp tăng sau đó.
- **`12-10` → `12-11` — No Supply rồi thử cung:** GT khớp co về **28.7 và 28.0 tỷ (≈ 30% TB 20D 93.9 tỷ)** trong biên độ hẹp 48,000–49,100; phiên `12-11` đóng đúng đáy 48,000 nhưng thanh khoản cực thấp → không có lực bán chủ động; khối ngoại vẫn mua ròng +9.9 / +5.9 tỷ.
- **`12-14` → `12-16` — Chuyển động cầu có chủ đích:** giá tăng 48,700 → 49,350 → **49,600** (đóng cửa cao nhất trong 10 phiên, sát đỉnh phiên 49,800), khối ngoại mua ròng **+29.3 tỷ** (`12-14`, lớn nhất kỳ) và **+17.3 tỷ** (`12-15`); KL thỏa thuận lớn ở `12-14/12-15` hàm ý có dòng vốn tổ chức dịch chuyển cổ phiếu — **tích cực nhưng cần quan sát tính liên tục** vì GT khớp lệnh vẫn mỏng.
- **Tổng 9 phiên đủ dữ liệu:** khối ngoại **mua ròng +127.6 tỷ (8/9 phiên dương)**, GT khớp TB **43.9 tỷ/phiên** (≈ 47% TB 20D) → nhịp tăng chưa có xác nhận bằng thanh khoản khớp lệnh; điều kiện bứt phá cần GT ≥ ~90–100 tỷ/phiên. *(Ngày `2026-12-16` chưa có `val_b`/`fn_b` trong snapshot Supabase.)*

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`47,000 – 49,500`** (đáy Spring `12-09` 47,350 + POC 60D 48,563–50,175 + `MA20` 49,438); hỗ trợ cứng **`46,950`** (đáy 52W/đáy sau chia).
- **Vùng kháng cự ngắn / Điểm kích hoạt Breakout:** **`50,175 – 51,900`** (HVN 12.37% + `MA50` 51,923); vượt bền vững kèm GT khớp ≥ 90–100 tỷ/phiên mở ra cụm **`53,400 – 55,013`** (HVN 60D 23.67%).
- **Mục tiêu trung hạn (Target):** **`55,000 – 55,700`** (HVN 60D/120D) → **`~59,700`** (đỉnh 52W quy đổi 89,500 ÷ 1.5).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng **`46,950`** kèm khối lượng lớn.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) **Chất lượng lợi nhuận:** LNST CĐ mẹ Q2/2026 (1,124.2 tỷ) chiếm 41.7% TTM và có khả năng chứa khoản không lặp lại; biên gộp Q3/2026 giảm còn 31.77%; (ii) **Độ nhạy chu kỳ thương mại/thuế quan** xuất nhập khẩu toàn cầu đối với sản lượng cảng & logistics; (iii) **Định giá không còn rẻ**: `EV/EBITDA 16.08x` > đỉnh FY2021–25 (15.17x), `P/B (ex-MI) 2.27x` ≈ trung bình; (iv) **Capex tái khởi động** (`CIP` +18.0% QoQ, Capex Q3 -658.5 tỷ); (v) **Lợi ích CĐTS 12.97% VCSH** và 568.7 tỷ lợi nhuận TTM chảy ra ngoài CĐ mẹ; (vi) **Khối ngoại bán ròng 1 năm -1,087.8 tỷ** và biến động cao (`Vol 1Y` 33.60%).
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN GIỮ TRONG `WATCHLIST` & RỔ CORE (`10%` sleeve Core)** — sức mạnh giá tương đối vượt trội (YTD +32.6 pt so với VNINDEX), tiền ròng 8.4% vốn hóa và dòng tiền `CFO` TTM 2,055.5 tỷ. **Chiến lược:** tái cân bằng/gom tại `47,000–49,500` (vùng Spring + POC 60D), **không mua đuổi** trên `51,900` khi chưa có GT khớp lệnh ≥ 90–100 tỷ/phiên; theo dõi BCTC Q4/2026 để xác nhận tính bền vững của biên gộp và các khoản ngoài `EBIT`.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/E (ex-MI) ~ 11.95x` (chuẩn hóa ~15.6x), `P/B (ex-MI) ~ 2.27x`, `EV/EBITDA ~ 13.31x` (giá `49,600`) | **Active (`CORE`)** | Nâng cấp báo cáo FY2021–Q3/2026 + TTM; cảnh báo Q2/2026 bất thường, GDKHQ thưởng 50% `2026-10-07` làm nhiễu `MA100/200`, 52W, VP 120D/250D; chờ BCTC Q4/2026 |
| Q3/2026 (bản trước) | `2026-12-21` | `P/E (ex-MI) 11.95x`, `P/B (ex-MI) 2.27x` (giá `49,600`) | Active (`CORE`) | Khởi tạo từ Supabase; chỉ có FY2022–FY2025 & Q3/2026 |
