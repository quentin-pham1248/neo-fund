# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — FPT

> **Mã cổ phiếu:** `FPT` — Công ty Cổ phần FPT (FPT Corporation)
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Công nghệ thông tin, Viễn thông, Giáo dục)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025, Q4/2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **47,050 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **1,885.73 triệu CP** | `raw_json->'statistics'->>'numberOfSharesMktCap'` (đã gồm CP thưởng 10%) |
| Vốn hóa ước tính tại `2026-12-21` | **88,723.6 tỷ VND** | `47,050 × 1,885.73M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **60,248.1 / 10,287.6 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isa3`, `isa22`) |
| `P/E` (**ex-MI**) / `P/B` (**ex-MI**) | **8.75x / 2.10x** | EPS TTM (ex-MI) **5,455 VND**; BVPS (ex-MI) Q3/2026 **22,736 VND** (`bsa210` = 1,165.8 tỷ, 2.65% VCSH) |
| `EV/EBITDA` (Vietcap Q3/2026 / ước tính lại) | **9.19x / 6.99x** | `statistics.evToEbitda`; tính lại = (vốn hóa + nợ ròng âm) / EBITDA TTM 11,128.0 tỷ |
| Thanh khoản TB 20 phiên / 60 phiên | **631.03 / 482.94 tỷ VND/phiên** | `market_prices_daily.total_match_value` (đạt chuẩn thanh khoản rổ Core) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **34 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` |

**Luận điểm cốt lõi:**
FPT vẫn là doanh nghiệp phi tài chính có chất lượng sinh lời cao nhất rổ Core (`ROE = 26.02%`, `ROA = 13.46%`, `ROIC = 14.88%`) và có bảng cân đối **tiền ròng +12,230.6 tỷ VND** (tiền & đầu tư ngắn hạn 28,827.0 tỷ vs nợ vay 16,596.4 tỷ; `D/E = 0.71x`). Tuy nhiên, giai đoạn 2026 có **hai điểm đứt gãy cần theo dõi**: (i) **cấu trúc hợp nhất thay đổi** — doanh thu quý rơi từ 20,225.4 tỷ (Q4/2025) xuống 12,480.0 tỷ (Q1/2026), tổng tài sản từ 88,142.0 → 68,586.1 tỷ và lợi ích CĐTS (`bsa210`) từ 7,265.1 → 1,170.0 tỷ, trong khi LNST CĐ mẹ gần như đi ngang (2,509.5 → 2,487.4 tỷ); (ii) **biên lợi nhuận gộp quý co hẹp** từ 34.84% (Q4/2025) xuống 31.00% (Q3/2026). Thị trường đã **re-rating mạnh**: `P/E (ex-MI)` từ `29.96x` (FY2023) xuống **8.75x**, giá giảm **-43.14% YTD** và **-56.07%** từ đỉnh 52 tuần (chưa điều chỉnh CP thưởng 10%). Vùng `46,000–48,000 VND` đang được khối ngoại mua ròng liên tục (**9/9 phiên gần nhất mua ròng, tổng +1,011.8 tỷ**), cho thấy nền giá đang được hấp thụ.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 35,657.3 | 44,009.5 | 52,617.9 | 62,848.8 | 70,112.8 | 20,225.4 | 12,480.0 | 13,788.5 | 13,754.2 | **60,248.1** |
| Lợi nhuận gộp (`isa5`) | 13,632.0 | 17,167.3 | 20,319.6 | 23,698.3 | 25,888.5 | 7,047.3 | 4,244.9 | 4,279.7 | 4,264.3 | **19,836.2** |
| EBIT (`statistics.ebit`) | 5,415.0 | 6,794.6 | 8,451.6 | 10,508.3 | 10,988.5 | 10,988.5* | 10,425.7* | 9,956.6* | 9,021.2* | **9,021.2** |
| EBITDA (`statistics.ebitda`) | 7,058.9 | 8,627.6 | 10,738.1 | 13,043.6 | 13,902.7 | 13,902.7* | 13,105.8* | 12,349.5* | 11,128.0* | **11,128.0** |
| Chi phí lãi vay (`isa8`) | -484.0 | -645.7 | -832.6 | -551.6 | -809.8 | -207.0 | -179.5 | -212.6 | -220.4 | **-819.4** |
| LNST hợp nhất (`isa20`) | 5,349.3 | 6,491.3 | 7,788.0 | 9,427.4 | 11,232.3 | 2,995.0 | 2,476.8 | 2,570.3 | 2,729.3 | **10,771.4** |
| Lợi ích CĐTS (`isa21`) | 1,011.9 | 1,181.2 | 1,322.9 | 1,570.7 | 1,856.2 | 485.4 | -10.6 | 2.8 | 6.2 | **483.8** |
| LNST CĐ mẹ (`isa22`) | 4,337.4 | 5,310.1 | 6,465.2 | 7,856.8 | 9,376.1 | 2,509.5 | 2,487.4 | 2,567.6 | 2,723.1 | **10,287.6** |

*\*Ghi chú kiểm chứng: Với các kỳ quý (`Q`), `ebit`/`ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (RATIO_TTM)**; các dòng `isa*` là số của riêng quý. TTM tổng hợp theo `ttm_summary.json` (DT 60,248.1; LNST CĐ mẹ 10,287.6; LNTT 12,273.3).*

**Nhận xét tăng trưởng:**
- **Giai đoạn 2022–2025 tăng trưởng kép rất đều:** DT +23.4% / +19.6% / +19.4% / +11.6% YoY; LNST CĐ mẹ +22.4% / +21.8% / +21.5% / +19.3% YoY. Riêng FY2025: DT +11.6% (70,112.8 tỷ) nhưng EBIT chỉ +4.6% và EBITDA +6.6% → đòn bẩy hoạt động bắt đầu suy yếu, trong khi LNST hợp nhất vẫn tăng +19.1% (phần chênh so với EBIT cần giải thích bằng thu nhập tài chính/khác — dữ liệu staged chưa tách riêng).
- **9T/2026 so với 9T/2025 (tính = FY2025 − Q4/2025):** DT **40,022.7 vs 49,887.4 tỷ (-19.8%)**, LN gộp 12,788.9 vs 18,841.2 tỷ (-32.1%) nhưng LNST CĐ mẹ **7,778.1 vs 6,866.6 tỷ (+13.3%)**. Sự lệch pha này phản ánh thay đổi phạm vi hợp nhất/cơ cấu sở hữu (lợi ích CĐTS rơi từ 485.4 tỷ ở Q4/2025 về gần 0 từ Q1/2026) — *chưa thể kết luận nguyên nhân chính xác từ dữ liệu Supabase; cần đối chiếu thuyết minh BCTC FY2026*.
- **QoQ 2026:** Q1 DT -38.3% so với Q4/2025 (hiệu ứng cấu trúc), Q2 +10.5%, Q3 -0.2% (13,754.2 tỷ). LNST CĐ mẹ tăng đều: Q1 2,487.4 → Q2 2,567.6 (+3.2%) → Q3 **2,723.1 tỷ (+6.1% QoQ, +8.5% so với Q4/2025)**.
- **TTM Q3/2026:** DT 60,248.1 tỷ, LNST CĐ mẹ **10,287.6 tỷ**, cao hơn FY2025 +9.7%, dù doanh thu TTM thấp hơn FY2025 -14.1%.

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 38.23% | 39.01% | 38.62% | 37.71% | 36.92% | 35.82% | 34.68% | **32.92%** |
| Biên EBIT (`ebitMargin`) | 15.19% | 15.44% | 16.06% | 16.72% | 15.67% | 15.67% | 15.63% | **14.97%** |
| Biên ròng (`afterTaxProfitMargin`) | 15.00% | 14.75% | 14.80% | 15.00% | 16.02% | 16.70% | 17.18% | **17.88%** |
| `ROE` | 21.67% | 27.24% | 28.10% | 28.69% | 28.29% | 26.82% | 26.47% | **26.02%** |
| `ROA` | 9.09% | 10.08% | 11.55% | 11.88% | 11.71% | 12.08% | 12.78% | **13.46%** |
| `ROIC` | 13.04% | 18.00% | 19.22% | 20.74% | 16.95% | 18.54% | 16.75% | **14.88%** |
| `DSO` (ngày thu tiền) | 60.3 | 58.9 | 59.1 | 56.9 | 60.6 | 62.5 | 64.8 | **67.6** |
| `DIO` (ngày tồn kho) | 25.1 | 25.5 | 21.7 | 17.3 | 17.6 | 16.5 | 15.1 | **15.4** |
| `DPO` (ngày trả tiền) | 47.1 | 41.3 | 32.8 | 32.8 | 34.1 | 25.1 | 23.8 | **22.0** |
| Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`) | 38.2 | 43.0 | 48.0 | 41.5 | 44.1 | 53.9 | 56.1 | **60.9** |

*Các chỉ số quý (Q1–Q3/2026) của Vietcap là số TTM. Chu kỳ tiền mặt được tính chuẩn lại theo công thức **`CCC = DSO + DIO − DPO`** (thay cho trường `statistics.cashCycle` của Vietcap vốn ghi nhận cao bất thường, ví dụ Q3/2026 là `117.2` ngày).*

**Nhận xét:**
- **Biên gộp suy giảm có hệ thống:** 39.01% (FY2022) → 36.92% (FY2025) → **32.92% (TTM Q3/2026)**. Biên gộp riêng quý: Q4/2025 **34.84%**, Q1/2026 34.01%, Q2/2026 31.04%, Q3/2026 **31.00%** (tính `isa5 / isa3` từng quý) — đây là điểm yếu lớn nhất của luận điểm, cần xác nhận là do cơ cấu doanh thu (tỷ trọng dịch vụ/viễn thông–giáo dục sau tái cấu trúc) hay áp lực giá vốn.
- **Biên ròng mở rộng** (15.00% FY2024 → **17.88%**) chủ yếu do **mẫu số doanh thu thu hẹp** (TTM -14.1% so với FY2025) trong khi LNST hợp nhất TTM (10,771.4 tỷ) chỉ giảm -4.1% so với FY2025 (11,232.3 tỷ) — *không* phải do biên hoạt động cải thiện (biên EBIT giảm 15.67% → 14.97%). Với cổ đông, điểm tích cực thật là lợi ích CĐTS về gần 0 nên **LNST CĐ mẹ TTM tăng +9.7%**.
- **`ROE` ổn định 26–28%** (cao nhất rổ Core), `ROA` tăng lên 13.46% do tổng tài sản thu hẹp; **`ROIC` giảm từ 20.74% (FY2024) xuống 14.88%** do vốn đầu tư bình quân thay đổi và EBIT TTM giảm 10,988.5 → 9,021.2 tỷ.
- **Vốn lưu động:** `DSO` kéo dài từ 56.9 lên **67.6 ngày** và `DPO` rút ngắn từ 34.1 xuống **22.0 ngày** → chu kỳ vốn lưu động hấp thụ thêm tiền (phù hợp `CFO` âm Q1/2026).

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 53,697.9 | 51,650.4 | 60,282.8 | 72,000.0 | 88,142.0 | **75,329.5** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 21,418.0 | 25,356.1 | 29,933.0 | 35,727.5 | 43,748.0 | **44,039.4** |
| Lợi ích CĐ không kiểm soát (`bsa210`) | 3,477.0 | 4,309.7 | 4,958.9 | 5,933.3 | 7,265.1 | **1,165.8** |
| **VCSH cổ đông công ty mẹ (`bsa78 - bsa210`)** | 17,941.0 | 21,046.4 | 24,974.1 | 29,794.2 | 36,482.9 | **42,873.6** |
| Tiền + Đầu tư ngắn hạn (`bsa2+bsa5`) | 26,148.6 | 19,487.4 | 24,383.4 | 31,100.7 | 40,153.1 | **28,827.0** |
| Tổng nợ vay (`bsa56+bsa71`) | 20,095.7 | 12,382.2 | 14,046.0 | 14,947.4 | 21,073.5 | **16,596.4** |
| **Nợ vay ròng (Net Debt; âm = tiền ròng)** | -6,052.9 | -7,105.2 | -10,337.4 | -16,153.3 | -19,079.6 | **-12,230.6** |
| XDCB dở dang (`CIP`, `bsa188`) | 1,290.6 | 1,062.2 | 1,315.3 | 2,559.8 | 1,605.1 | **1,131.0** |
| `D/E` (tổng nợ phải trả/VCSH) | 1.51x | 1.04x | 1.01x | 1.02x | 1.01x | **0.71x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 0.94x | 0.49x | 0.47x | 0.42x | 0.48x | **0.38x** |
| Thanh toán hiện hành / nhanh | 1.18 / 0.41 | 1.26 / 0.61 | 1.24 / 0.61 | 1.31 / 0.59 | 1.40 / 0.60 | **1.65 / 1.58‡** |
| `CFO` (`cfa18`) | 5,839.7 | 5,053.8 | 9,517.1 | 11,703.8 | 10,136.0 | **5,060.4 (TTM)** |
| `Capex` (`cfa19`) | -2,911.0 | -3,215.2 | -3,978.3 | -3,275.3 | -5,097.9 | **-3,001.1 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | +2,928.7 | +1,838.6 | +5,538.8 | +8,428.5 | +5,038.1 | **+2,059.3 (TTM)** |
| **Khả năng trả lãi (`ICR = EBIT / abs(Lãi vay)`)** | 11.19x | 10.52x | 10.15x | 19.05x | 13.57x | **11.01x (TTM)** |

*‡Hệ số thanh toán nhanh của Vietcap kỳ quý (Q1–Q3/2026: 1.57 / 1.52 / 1.58) dùng định nghĩa khác với kỳ năm (0.41–0.61) nên không so sánh trực tiếp; `CFO`/`Capex` kỳ Q3/2026 là tổng Q4/2025 → Q3/2026 (TTM = 5,060.4 / -3,001.1). ICR TTM = 9,021.2 / 819.4.*

**Điểm nhấn quan trọng:**
1. **Pháo đài tiền mặt nhưng đã "co lại" so với đỉnh FY2025:** tiền ròng +12,230.6 tỷ (≈ 6,486 VND/CP, **13.6% vốn hóa**), thấp hơn mức +19,079.6 tỷ cuối FY2025 do phạm vi hợp nhất thu hẹp (tổng tài sản -14.5%, tiền & ĐTNH -28.2% so với FY2025). `D/E` giảm từ 1.01x xuống **0.71x**; `Vay có lãi / VCSH` từ 0.48x xuống **0.38x**.
2. **Chất lượng dòng tiền TTM yếu hơn lợi nhuận:** `CFO` TTM **5,060.4 tỷ** chỉ bằng **0.49x** LNST CĐ mẹ TTM (FY2021–FY2025: 1.35x / 0.95x / 1.47x / 1.49x / 1.08x). Nguyên nhân chính là **`CFO` âm -2,847.8 tỷ ở Q1/2026** (tín hiệu vốn lưu động: `DSO` 67.6 ngày, `DPO` 22.0 ngày); hai quý sau phục hồi **+1,702.1 tỷ (Q2)** và **+2,097.6 tỷ (Q3)**. `FCF` TTM vẫn dương **+2,059.3 tỷ** và `FCF` dương ở cả 5 năm FY2021–FY2025 và TTM.
3. **Capex ổn định ở mức ~3.000–5.000 tỷ/năm; `CIP` thấp:** `CIP` chỉ 1,131.0 tỷ (Q3/2026, giảm so với 2,559.8 tỷ FY2024) — FPT không ở trong chu kỳ xây dựng cơ bản nặng; Capex quý 2026: -589.1 / -747.4 / -692.3 tỷ.
4. **Khả năng trả lãi dư dả:** `ICR` TTM **11.01x** (FY2024 đỉnh 19.05x); lãi vay quý 2026 chỉ 179.5–220.4 tỷ so với EBIT TTM 9,021.2 tỷ.
5. **Chính sách cổ tức bền vững** (`corporate_events`): **2 đợt × 1,000 VND tiền mặt/năm** (≈ **4.19%** trên giá 47,750) + cổ phiếu thưởng 10–20% hằng năm; chi tiết ở mục 2.4.

### 2.4. Định giá (Loại trừ Lợi ích CĐ thiểu số — ex-MI), Sự kiện Doanh nghiệp & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = (2,509.5 + 2,487.4 + 2,567.6 + 2,723.1) / 1,885.73M` = **5,455 VND** → `P/E (ex-MI) = 47,750 / 5,455 =` **8.75x** *(nếu cộng cả lợi ích CĐTS `isa21` TTM = 483.8 tỷ: EPS 5,712 VND, P/E 8.36x)*.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares = (44,039.4 - 1,165.8) / 1,885.73M` = **22,736 VND** → `P/B (ex-MI) = 47,750 / 22,736 =` **2.10x** *(gộp CĐTS: BVPS 23,354 VND, P/B 2.04x; `bsa210` chiếm chỉ 2.65% VCSH ở Q3/2026 so với 16.61% cuối FY2025 → chênh lệch ex-MI vs gộp gần như biến mất sau tái cấu trúc)*.
- **So sánh lịch sử định giá (Vietcap `statistics`, đầu kỳ vs hiện tại):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | Min–Max / TB FY2021–25 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `P/E` Vietcap | 16.09x | 19.85x | 29.96x | 17.94x | 8.85x | 13.62x | 12.36x | 10.72x | **8.89x** | 8.85x–29.96x / 18.54x |
| `P/B` Vietcap | 3.89x | 5.01x | 7.76x | 4.73x | 2.27x | 3.51x | 3.09x | 2.69x | **2.14x** | 2.27x–7.76x / 4.73x |
| `EV/EBITDA` Vietcap | 11.97x | 12.91x | 18.57x | 11.24x | 6.73x | 10.41x | 9.90x | 9.59x | **9.19x** | 6.73x–18.57x / 12.28x |

  - `P/E (ex-MI) 8.75x` thấp hơn **~53%** so với trung bình FY2021–FY2025 (18.54x) và thấp hơn **~71%** so với đỉnh FY2023 (29.96x); khớp sát Vietcap Q3/2026 (`8.89x`). `P/B (ex-MI) 2.10x` thấp hơn trung bình 4.73x (**-56%**) trong khi `ROE` vẫn 26.02% → mức `P/B` thấp nhất 6 năm gắn với `ROE` thuộc nhóm cao nhất thị trường.
  - `EV/EBITDA`: Vietcap Q3/2026 `9.19x`; ước tính lại ở giá 47,750 (EV = vốn hóa 90,043.6 − tiền ròng 12,230.6 = 77,813.0 tỷ; EBITDA TTM 11,128.0 tỷ) = **6.99x** (7.10x nếu cộng `bsa210`). *Lưu ý: giá trị năm FY2025 (8.85x / 2.27x / 6.73x) của Vietcap lệch so với số snapshot Q4/2025 (13.62x / 3.51x / 10.41x) do cách lấy giá tham chiếu khác nhau — dùng khoảng FY làm tham chiếu thô, ưu tiên số quý và số tự tính.*
- **Sự kiện doanh nghiệp (`corporate_events`, 2021 → 2026) — số CP Vietcap điều chỉnh hồi tố:** `numberOfSharesMktCap` đã tăng từ 1,714.33M (Q1/2026) lên **1,885.73M** (Q2/2026 = ×1.10) dù ngày GDKHQ thưởng 10% là `2026-09-21`.

| Năm | Cổ tức tiền mặt (VND/CP, ngày GDKHQ) | Cổ phiếu thưởng / cổ tức bằng CP (ngày GDKHQ) | ESOP / CBCNV |
| :---: | :--- | :--- | :--- |
| 2021 | 1,000 (`2021-06-01`, đợt 2/2020); 1,000 (`2021-08-16`, đợt 1/2021) | 15% (`2021-06-01`) | `2021-04-07` |
| 2022 | 1,000 (`2022-06-13`, đợt 2/2021); 1,000 (`2022-08-24`, đợt 1/2022) | 20% (`2022-06-13`) | `2022-05-10` |
| 2023 | 1,000 (`2023-07-05`, đợt 2/2022); 1,000 (`2023-08-24`, đợt 1/2023) | 15% (`2023-07-05`) | `2023-05-08` |
| 2024 | 1,000 (`2024-06-12`, đợt 2/2023); 1,000 (`2024-12-02`, đợt 1/2024) | 15% thưởng (`2024-06-12`) | 0.499% (`2024-10-09`) |
| 2025 | 1,000 (`2025-06-12`, đợt 2/2024); 1,000 (`2025-12-01`, đợt 1/2025) | 15% thưởng (`2025-07-21`) | 0.472% (`2025-05-07`) |
| 2026 | 1,000 (`2026-05-28`, đợt 2/2025); 1,000 (`2026-11-27`, đợt 1/2026) | **10% thưởng (`2026-09-21`)** | 0.499% (`2026-06-24`) |

  - **Tác động kỹ thuật của GDKHQ (rất quan trọng khi đọc MA/52W/Volume Profile):** (i) Thưởng 10% (`2026-09-21`) làm giá tham chiếu mất ~**9.09%** một cách cơ học; `market_prices_daily` lưu giá **chưa điều chỉnh** nên `MA100` (60,037), `MA200` (67,011), **đỉnh 52 tuần 108,700**, Volume Profile **120D/250D** trộn giá trước & sau thưởng. Quy đổi gần đúng (÷1.1): đỉnh 52W ≈ **98,818** → drawdown thực chất ≈ **-51.7%** (thay vì -56.07%). (ii) Cổ tức tiền mặt 1,000 VND (`2026-11-27`, ≈ 2.1% giá) nằm trong cửa sổ `MA20`, ảnh hưởng nhỏ. (iii) `MA20`/`MA50` và Volume Profile 60D hầu như không bị nhiễu (cửa sổ bắt đầu ≈ ngày GDKHQ).
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **34 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **85.93 triệu CP** (~**4,468.7 tỷ VND**), tỷ trọng TB **6.52%** (cao nhất **13.88%**).
  - Danh sách: `AHF-AVOF`, `BVFED`, `BVPF`, `CGS FULLGOAL`, `CSOP FTSE VN`, `E1VFVN30`, `FUBON FTSE VN`, `FUCTVGF3/4/5`, `FUEABVND`, `FUEBFVND`, `FUEKIV30`, `FUEKIVND`, `FUEMAV30`, `FUEMAVND`, `FUEMITEC`, `FUESSV30`, `FUETPVND`, `FUEVCDIV`, `FUEVFVND`, `FUEVN50G`, `JFVNOPP`, `LPLF`, `LVF`, `MSCI VN`, `NTPPF`, `TIANHONG VN`, `VCBF-AIF/BCF/MGF/TBF`, `VNDAF`, `XTRACKERS VIETNAM SWAP UCITS ETF` — phủ gần như toàn bộ ETF/quỹ chủ động lớn, thể hiện FPT là **cổ phiếu "must-own"** của thị trường.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `FPT` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **47,050** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 46,635 / 49,739 / 56,202 / 60,416 | 1,659 / 1,700 / 1,740 / 1,768 | FPT **trên `MA20` (+2.51%)** (VNINDEX dưới `MA20` -0.57%); dưới `MA50` -6.78%, `MA100` -20.47%, `MA200` -28.74% (MA100/200 bị nhiễu bởi CP thưởng 10%) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 95,282 / 43,059 | 1,933 / 1,586 | Drawdown **-50.62%** từ đỉnh 52W, cách đáy 52W **+9.27%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **66.50** | 59.37 | Động lượng ngắn hạn mạnh nhất nhóm Core có dữ liệu, sát vùng quá mua 70 |
| `ATR(14)` / Biến động 1 năm | **1,707 VND (3.58%)** / **32.41%** | 23 pts (1.41%) / 19.61% | Biên độ dao động gấp ~1.7x thị trường — tâm lý còn bất ổn sau re-rating |
| Lợi suất `1W` / `1M` / `3M` | **+0.74% / -1.12% / -27.68%** | -0.86% / -4.57% / -9.06% | Vượt trội VNINDEX 1W (+1.60 pt), 1M (+3.45 pt); kém 3M (-18.62 pt) |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | -25.01% / -43.97% / -43.44% / -22.96% | -12.88% / -9.29% / -3.60% / +45.28% | Tụt hậu sâu trung-dài hạn: YTD -36.03 pt; 3Y -68.40 pt |
| Thanh khoản TB `20D` / `60D` (KL; GT) | 14.25M CP; 631.03 tỷ / 10.31M CP; 482.94 tỷ | 646.5M / 674.1M CP | Thanh khoản 20D cao hơn 60D **+30.7%** → dòng tiền quay lại cổ phiếu |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` | **+595.81 / -2,761.19 / -17,326.68 tỷ** | -14,462 / -44,341 / -135,231 tỷ | **Đảo chiều mua ròng 20 phiên**; FPT chiếm ~12.8% tổng lượng bán ròng 1 năm của VNINDEX |

### 3.2. Bản đồ Volume Profile (tính trực tiếp từ `market_prices_daily`, 20 mức giá)

*Lưu ý: Volume Profile dựa trên giá **chưa điều chỉnh**; cột "quy đổi" là ước tính chia 1.1 cho các bin trước `2026-09-21`.*

| Khung nhìn | `POC` (tâm vùng khối lượng lớn nhất) | Top cụm `HVN` chính (% KL giao dịch) | Ý nghĩa cung–cầu |
| :--- | :---: | :--- | :--- |
| **60 phiên** | **48,130 – 48,975** (13.07%) | 44,749–45,594 (12.47%); 47,285–48,130 (8.32%); 45,594–46,439 (8.26%) | Cụm 44.9–49.6k chiếm **47.05%** KL 60D → nền tích lũy sau GDKHQ; giá 47,750 nằm ở **giữa khối lượng**, POC là hỗ trợ lõi; cản kế tiếp 56.5–57.7k |
| **120 phiên** | **64,520 – 65,495** (10.86%) | 63,544–64,520 (8.93%); 47,936–48,912 (6.91%); 45,010–45,985 (6.43%) | Bimodal: **nền mới 45.3–48.4k (19.25%)** và vùng cung cũ 70–73k (25.64%, quy đổi ≈ 63.8–66.6k) |
| **250 phiên (1Y)** | **64,819 – 66,994** (17.91%) | 62,643–64,819 (16.76%); 66,994–69,170 (6.48%); 60,467–62,643 (5.51%) | Vùng cung kẹp dài hạn **69.7–76.2k = 36.45% KL năm** (quy đổi ≈ 63.4–69.3k); nền đáy mới 43.75–50.2k chỉ 13.27% → "cuộc chơi" còn mỏng, cần tích lũy thêm |
| **500 phiên (2Y)** | **61,466 – 65,147** (14.34%) | 87,236–90,917 (13.92%); 83,554–87,236 (12.10%) | Vùng hỗ trợ/cân bằng dài hạn **61,466–65,147**; cung lớn phía trên **83,554–90,917** (~26.0% KL) |

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-03` → `2026-12-21`)

| Ngày | Open | High | Low | Close | KL (CP) | GT khớp (tỷ) | Khối ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-03` | 45,050 | 46,000 | 44,100 | 45,600 | 15,258,449 | 646.76 | +60.35 |
| `2026-12-04` | 45,600 | 47,350 | 45,600 | 46,800 | 17,923,954 | 827.46 | +169.25 |
| `2026-12-07` | 46,800 | 47,700 | 46,550 | 47,250 | 12,196,114 | 567.50 | +70.27 |
| `2026-12-08` | 47,300 | 49,300 | 47,250 | 47,850 | 23,545,807 | 1,078.21 | +223.31 |
| `2026-12-09` | 47,950 | 48,000 | 44,550 | 47,400 | 10,911,483 | 510.06 | +101.06 |
| `2026-12-10` | 47,400 | 48,500 | 47,100 | 48,300 | 9,880,253 | 473.79 | +81.33 |
| `2026-12-11` | 47,500 | 48,100 | 47,500 | 47,600 | 8,807,775 | 397.27 | +108.93 |
| `2026-12-14` | 47,650 | 48,450 | 47,650 | 47,700 | 7,296,625 | 349.84 | +61.75 |
| `2026-12-15` | 47,800 | 48,850 | 46,950 | 48,700 | 11,573,852 | 553.38 | +135.57 |
| `2026-12-21` | 48,700 | 49,000 | 47,750 | 47,750 | 7,788,700 | *chưa đồng bộ* | *chưa đồng bộ* |

- **Nhịp bứt phá có dòng tiền (`12-03` → `12-08`):** giá từ 45,600 lên 47,850 (+4.9%), GT bật từ 646.8 → 827.5 tỷ (`12-04`), nghỉ 567.5 tỷ (`12-07`) rồi lên **1,078.2 tỷ (phiên `12-08`, gấp 1.7x TB 20D 631.0 tỷ)**; khối ngoại mua ròng **+223.3 tỷ** đúng phiên đỉnh thanh khoản. Phiên `12-08` đóng cửa 47,850 sau khi chạm 49,300 (bóng trên 1,450 VND) → dấu hiệu **chốt lời/kiểm tra cung** tại 49–49.5k.
- **Phiên `12-09` mang đặc điểm Shakeout / Spring:** biên độ **3,450 VND** (47,950 → quét đáy **44,550**, sát đáy 52W 43,750) nhưng **đóng cửa 47,400, ở 82.6% biên độ**, GT chỉ 510.1 tỷ (-52.7% so với hôm trước) và khối ngoại vẫn **mua ròng +101.1 tỷ** → cung giá thấp được hấp thụ, không có phân phối.
- **`12-10` → `12-14` — No Supply:** giá giữ 47,600–48,300 trong biên độ hẹp, GT co từ 473.8 → 397.3 → **349.8 tỷ (thấp nhất kỳ, ~55% TB 20D)** trong khi khối ngoại tiếp tục mua ròng (+81.3 / +108.9 / +61.8 tỷ). Đây là kiểu "nén" lành mạnh trước một nhịp xác nhận.
- **`12-15` xác nhận nhẹ, `12-16` hụt hơi:** `12-15` tăng +2.1% lên **48,700** (GT 553.4 tỷ, khối ngoại +135.6 tỷ) nhưng `12-16` **đóng cửa tại đáy phiên 47,750 (-1.95%)** sau khi mở 48,700, KL 7.79M CP (thấp hơn TB 20D 14.25M) → bị bán ở vùng cản 48.4–49.0k, chưa đủ bằng chứng breakout.
- **Tổng 9 phiên đủ dữ liệu:** khối ngoại **mua ròng +1,011.8 tỷ (9/9 phiên dương)**, GT khớp TB **600.5 tỷ/phiên**, giá +4.7% (45,600 → 47,750). *(Ngày `2026-12-21` chưa có `val_b`/`fn_b` trong snapshot Supabase.)*

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`44,900 – 46,600`** (POC 60D 44,913–46,075 + `MA20` 46,580); hỗ trợ cứng **`43,750 – 44,550`** (đáy 52W + đáy Spring `12-09`).
- **Vùng kháng cự ngắn / Điểm kích hoạt Breakout:** **`48,400 – 49,600`** (HVN 60D + đỉnh `12-08` 49,300); vượt bền vững kèm GT ≥ **800 tỷ/phiên** mở ra **`51,200`** (`MA50`) và cụm **`56,500 – 57,700`** (HVN 60D 8.22%).
- **Mục tiêu trung hạn:** **`60,000`** (`MA100` 60,037) → **`63,400 – 69,300`** (vùng POC 120D/250D đã quy đổi sau CP thưởng, cần xác nhận lại sau khi đủ dữ liệu hậu GDKHQ).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng **`43,750`** (đáy 52W) kèm khối lượng lớn.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) **Biên gộp suy giảm liên tục** (34.84% → 31.00% theo quý) và `ROIC` giảm 20.74% → 14.88%; (ii) **Thay đổi phạm vi hợp nhất** khiến DT/tài sản TTM không so sánh được với FY2025 — cần kiểm chứng thuyết minh BCTC FY2026; (iii) `CFO` TTM chỉ 0.49x LNST CĐ mẹ, vốn lưu động chiếm dụng (`DSO` 67.6 ngày); (iv) Cung kẹp trung hạn rất dày ở `63,400–69,300` (quy đổi) và biến động cao (`ATR` 3.58%, `Vol 1Y` 32.41%); (v) RSI 66.5 gần quá mua sau nhịp hồi 4.7% — dễ rung lắc về `46,000–46,600`.
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN GIỮ TRONG `WATCHLIST` & RỔ CORE (`10%` sleeve Core)**. `P/E (ex-MI) 8.75x`, `P/B (ex-MI) 2.10x`, tiền ròng 13.6% vốn hóa, `ROE 26%` và dòng vốn ngoại mua ròng 9/9 phiên ủng hộ **tích lũy/tái cân bằng theo tỷ trọng mục tiêu**, ưu tiên mua ở nhịp điều chỉnh về `44,900–46,600`; **không đuổi giá** trên `49,600` khi chưa có xác nhận thanh khoản.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/E (ex-MI) ~ 8.75x`, `P/B (ex-MI) ~ 2.10x`, `EV/EBITDA ~ 6.99x` (giá `47,750`) | **Active (`CORE`)** | Nâng cấp báo cáo FY2021–Q3/2026 + TTM; ghi nhận thay đổi hợp nhất (`bsa210` 7,265.1 → 1,165.8 tỷ), GDKHQ thưởng 10% `2026-09-21`; chờ BCTC Q4/2026 |
| Q3/2026 (bản trước) | `2026-12-21` | `P/E (ex-MI) 8.75x`, `P/B (ex-MI) 2.10x` (giá `47,750`) | Active (`CORE`) | Khởi tạo từ Supabase; chỉ có FY2022–FY2025 & Q3/2026 |
