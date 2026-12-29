# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — MWG

> **Mã cổ phiếu:** `MWG` — Công ty Cổ phần Đầu tư Thế Giới Di Động (Mobile World Investment Corp.)
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Bán lẻ ICT/CE & Bách hóa)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **67,300 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **1,475.69 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-21` | **99,313.9 tỷ VND** | `67,300 × 1,475.69M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **190,147.5 / 11,180.0 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isa3`, `isa22`) |
| `P/E` (ex-MI) / `P/B` (ex-MI) | **8.88x / 2.10x** | EPS TTM (ex-MI) **7,576 VND**; BVPS Q3/2026 (ex-MI) **31,995 VND** (`bsa210 = 5,180.5 tỷ`, 9.89% VCSH) |
| `EV/EBITDA` (Q3/2026 Vietcap / ước tính tại `67,300`) | **9.65x / 5.36x** | `statistics.evToEbitda`; tính lại = (vốn hóa `99,313.9` − tiền ròng `31,996.9` + `bsa210` `5,180.5`) / `EBITDA` TTM `13,518.3` |
| Thanh khoản TB 20 phiên / 60 phiên | **175.38 / 192.66 tỷ VND/phiên** | `market_prices_daily.total_match_value` (đạt chuẩn ≥ 10–20 tỷ) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **67 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` |

**Luận điểm cốt lõi:**
MWG đã hoàn tất màn **lội ngược dòng lợi nhuận** từ đáy 2023 (LNST CĐ mẹ **167.7 tỷ**) lên **11,180 tỷ TTM Q3/2026** (gấp 66 lần đáy, +58.9% so với FY2025) với `ROE = 29.65%` — **cao nhất toàn rổ Core**. Bảng cân đối chuyển sang **tiền ròng +31,997 tỷ VND** (tiền & ĐTNH 59,771 tỷ vs nợ vay 27,774 tỷ; ~30.8% vốn hóa). Cổ phiếu giao dịch ở `P/E ex-MI = 8.88x` và `P/B ex-MI = 2.10x` — thấp hơn ~33% trung bình `P/B` 5 năm (3.15x). Hai điểm cần giám sát: (i) **`CFO` TTM chỉ 2,432 tỷ (0.22x LNST CĐ mẹ)**, và (ii) **lợi ích CĐTS nhảy vọt** lên 5,180.5 tỷ trong Q3/2026 (9.89% VCSH) do giao dịch vốn bất thường.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 122,958.1 | 133,404.8 | 118,279.8 | 134,341.2 | 155,928.1 | 46,462.0 | 48,751.3 | 52,613.6 | **190,147.5** |
| Lợi nhuận gộp (`isa5`) | 27,632.1 | 30,862.0 | 22,520.6 | 27,499.2 | 31,001.9 | 9,710.1 | 10,809.2 | 11,421.3 | **40,695.2** |
| EBIT (`statistics.ebit`) | 5,894.6 | 6,644.2 | 436.3 | 4,083.6 | 7,074.9 | 8,394.1* | 10,241.8* | 11,995.8* | **11,995.8** |
| EBITDA (`statistics.ebitda`) | 8,815.3 | 10,184.5 | 3,787.6 | 6,997.0 | 8,965.8 | 10,170.0* | 11,889.1* | 13,518.3* | **13,518.3** |
| Chi phí lãi vay (`isa8`) | -674.4 | -1,362.1 | -1,447.7 | -1,137.2 | -1,470.7 | -415.4 | -436.3 | -456.2 | **-1,692.6** |
| LNST hợp nhất (`isa20`) | 4,901.4 | 4,101.7 | 167.8 | 3,733.3 | 7,072.6 | 2,757.6 | 3,354.9 | 3,521.1 | **11,717.2** |
| LNST CĐ mẹ (`isa22`) | 4,898.9 | 4,099.8 | 167.7 | 3,721.9 | 7,033.7 | 2,714.4 | 3,302.5 | 3,094.3 | **11,180.0** |

*\*Ghi chú kiểm chứng: Với các kỳ quý, `ebit`/`ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (RATIO_TTM)**. Q4/2025 đứng riêng: doanh thu 42,320.7; LN gộp 8,754.6; lãi vay -384.7; LNST CĐ mẹ 2,068.7 tỷ.*

**Nhận xét tăng trưởng:**
- **Chu kỳ 2021 → 2023:** Doanh thu tăng +8.5% (FY2022: 133,405 tỷ) rồi giảm **-11.3%** (FY2023: 118,280 tỷ). LNST CĐ mẹ -16.3% (FY2022) rồi **-95.9% (FY2023: 167.7 tỷ)** do biên EBIT chỉ 0.37% — giai đoạn sức mua tiêu dùng suy yếu và chi phí mở rộng chuỗi.
- **Phục hồi 2024–2025:** FY2024 doanh thu +13.6%, LNST CĐ mẹ 3,721.9 tỷ (gấp **22 lần** nền thấp FY2023); FY2025 doanh thu +16.1% (155,928 tỷ), LNST CĐ mẹ **+89.0%** (7,033.7 tỷ).
- **Tăng tốc 9T/2026:** Doanh thu 9T/2026 đạt **147,827 tỷ (+30.1% so với 9T/2025 = 113,607 tỷ)**; LNST CĐ mẹ 9T/2026 đạt **9,111 tỷ (+83.5% so với 9T/2025 = 4,965 tỷ)**. *(9T/2025 suy ra từ FY2025 trừ Q4/2025.)*
- **QoQ 2026:** Doanh thu tăng liên tục Q1 +9.8%, Q2 +4.9%, Q3 **+7.9%** (52,614 tỷ — quý cao nhất dữ liệu). LNST CĐ mẹ Q1 +31.2%, Q2 +21.7% rồi **Q3 -6.3% QoQ (3,094 tỷ)** dù LNST hợp nhất vẫn **+4.9% QoQ** (3,521.1 tỷ): chênh lệch do `isa21` (lợi nhuận thuộc CĐTS) vọt lên **426.9 tỷ** trong Q3 so với 52.4 tỷ ở Q2.
- TTM đưa EBIT lên **11,996 tỷ (+69.6% so với FY2025)** và EBITDA **13,518 tỷ (+50.8%)**; doanh thu TTM **+21.9%**, LNST CĐ mẹ TTM **+58.9%** so với FY2025.

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 22.47% | 23.13% | 19.04% | 20.47% | 19.88% | 20.16% | 20.72% | **21.40%** |
| Biên EBIT (`ebitMargin`) | 4.79% | 4.98% | 0.37% | 3.04% | 4.54% | 5.05% | 5.77% | **6.31%** |
| Biên ròng (`afterTaxProfitMargin`) | 3.99% | 3.07% | 0.14% | 2.78% | 4.54% | 4.98% | 5.63% | **6.16%** |
| `ROE` | 27.32% | 18.52% | 0.71% | 14.57% | 23.31% | 25.44% | 29.20% | **29.65%** |
| `ROA` | 8.99% | 6.90% | 0.29% | 5.70% | 9.11% | 9.97% | 11.16% | **11.76%** |
| `ROIC` | 13.09% | 16.40% | 0.90% | 7.37% | 11.21% | 13.11% | 15.65% | **14.96%** |
| `DSO` (ngày thu tiền) | 0.9 | 0.8 | 0.8 | 0.8 | 0.6 | 0.6 | 0.6 | **0.6** |
| `DIO` (ngày tồn kho) | 95.3 | 99.5 | 91.6 | 76.4 | 73.8 | 72.2 | 73.0 | **75.5** |
| `DPO` (ngày trả tiền) | 40.0 | 37.2 | 31.8 | 29.2 | 32.6 | 33.6 | 33.6 | **33.7** |
| Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`)* | 56.1 | 63.0 | 60.6 | 47.9 | 41.8 | 39.2 | 40.0 | **42.4** |

*\*Ghi chú kiểm chứng: Tính chuẩn theo `CCC = DSO + DIO - DPO` từ số `daySaleOutstanding`, `daysInventoryOutstanding`, `daysPayableOutstanding` trên Supabase (thay cho `statistics.cashCycle` của Vietcap, ví dụ Q3/2026 là `116.4` ngày).*

**Nhận xét:**
- **Biên EBIT mở rộng 5 kỳ liên tiếp** từ đáy 0.37% (FY2023) lên **6.31%** (TTM), cao hơn đỉnh trước đó (4.98% FY2022); biên gộp phục hồi 19.04% → **21.40%**. Biên gộp riêng quý: Q4/2025 20.69%, Q1 20.90%, Q2 22.17%, Q3 **21.71%** (11,421.3 / 52,613.6).
- **`ROE` 29.65%** (TTM; FY2021 27.32%; FY2025 23.31%) đạt đỉnh dữ liệu dù VCSH Q3/2026 vừa tăng mạnh (+44% QoQ) — chất lượng sinh lời rất cao; `ROIC` 14.96% giảm nhẹ so với Q2 (15.65%) do mẫu số vốn đầu tư tăng.
- **`CCC` (`DSO + DIO − DPO`)** rút ngắn mạnh từ đỉnh 63.0 (FY2022) về **41.8 ngày** (FY2025) và **42.4 ngày** (Q3/2026), nhờ `DIO` giảm từ 99.5 về ~75 ngày; `DSO` ≈ 0.6 ngày (bán lẻ thu tiền ngay). Lưu ý `DIO` đã nhích lên 75.5 ngày (từ 72.2 ở Q1) kéo `CCC` tăng nhẹ +3.2 ngày so với Q1 — dấu hiệu tồn kho tăng trước mùa cao điểm, liên quan đến `CFO` âm nhẹ ở Q3.

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 62,971.4 | 55,834.1 | 60,111.2 | 70,437.8 | 83,945.6 | **107,392.2** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 20,378.2 | 23,932.6 | 23,359.6 | 28,121.6 | 33,176.1 | **52,395.3** |
| Lợi ích CĐ không kiểm soát (`bsa210`) | 11.8 | 14.5 | 13.4 | 364.0 | 576.4 | **5,180.5** |
| **VCSH cổ đông công ty mẹ (`bsa78 - bsa210`)** | 20,366.4 | 23,918.1 | 23,346.2 | 27,757.6 | 32,599.7 | **47,214.8** |
| Tiền + Đầu tư ngắn hạn (`bsa2+bsa5`) | 18,378.6 | 15,130.2 | 24,302.7 | 34,221.7 | 38,874.2 | **59,770.9** |
| Tổng nợ vay (`bsa56+bsa71`) | 24,647.5 | 16,589.3 | 25,113.7 | 27,300.2 | 29,930.9 | **27,774.0** |
| **Nợ vay ròng (Net Debt)** | 6,268.9 | 1,459.1 | 811.0 | **-6,921.5** | **-8,943.3** | **-31,996.9** |
| `Net Debt / EBITDA` | 0.71x | 0.14x | 0.21x | -0.99x | -1.00x | **-2.37x** |
| XDCB dở dang (`CIP`, `bsa188`) | 79.7 | 123.9 | 4.5 | 24.5 | 90.9 | **45.3** |
| `D/E` (tổng nợ phải trả/VCSH) | 2.09x | 1.33x | 1.57x | 1.50x | 1.53x | **1.05x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 1.21x | 0.69x | 1.08x | 0.97x | 0.90x | **0.53x** |
| Thanh toán hiện hành / nhanh | 1.22 / 0.17 | 1.71 / 0.31 | 1.69 / 0.34 | 1.56 / 0.32 | 1.52 / 0.30 | **1.83 / 1.18†** |
| `CFO` (`cfa18`) | 171.4 | 7,976.3 | 3,435.8 | 8,517.3 | 6,096.1 | **2,431.7 (TTM)** |
| `Capex` (`cfa19`) | -4,976.9 | -4,465.4 | -523.4 | -303.7 | -888.5 | **-1,565.8 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | -4,805.5 | +3,510.9 | +2,912.4 | +8,213.6 | +5,207.6 | **+866.0 (TTM)** |
| Chi phí lãi vay (`isa8`) | -674.4 | -1,362.1 | -1,447.7 | -1,137.2 | -1,470.7 | **-1,692.6 (TTM)** |
| **Khả năng trả lãi (`ICR = EBIT / |Lãi vay|`)** | 8.74x | 4.88x | 0.30x | 3.59x | 4.81x | **7.09x** |

*†Vietcap tính `quickRatio` kỳ năm và kỳ quý theo định nghĩa khác nhau (cùng thời điểm 31/12/2025: 0.30 vs 0.98), nên `1.18` của Q3/2026 chỉ so sánh được với các quý 2026 (Q1 1.02, Q2 0.98).*

**Điểm nhấn quan trọng:**
1. **Chuyển từ nợ ròng sang tiền ròng:** Net Debt đảo chiều từ +6,269 tỷ (FY2021) sang **-31,997 tỷ (Q3/2026)** — tiền & ĐTNH tăng 59,771 tỷ (+53.8% so với FY2025, +9,427 tỷ chỉ riêng Q3), trong khi nợ vay đi ngang ~28–30 nghìn tỷ. `ICR` TTM **7.09x** (an toàn), lãi vay TTM chỉ 1,693 tỷ.
2. **Chất lượng dòng tiền cần giám sát:** `CFO` TTM chỉ **2,432 tỷ = 0.22x LNST CĐ mẹ**; hai trong bốn quý gần nhất âm (Q4/2025 `-611.9`, Q3/2026 `-531.3` tỷ; Q1 +1,193, Q2 +2,382). Tuy nhiên **lũy kế FY2022–FY2025**, `CFO` 26,026 tỷ = **1.73x** LNST CĐ mẹ (15,023 tỷ) nên đây nhiều khả năng là biến động vốn lưu động theo mùa/tồn kho (`DIO` 75.5 ngày) và dòng tiền chuyển vào ĐTNH — cần xác nhận ở Q4/2026. `Capex` rất thấp (0.8% doanh thu), `CIP` chỉ 45.3 tỷ → mô hình **asset-light**, `FCF` TTM dương **+866 tỷ** nhưng thấp nhất kể từ FY2021.
3. **Giao dịch vốn bất thường trong Q3/2026:** `bsa78` tăng **+16,044 tỷ QoQ** (36,351 → 52,395) trong khi LNST hợp nhất Q3 chỉ 3,521 tỷ; `bsa210` tăng **+4,509 tỷ** (671.8 → 5,180.5) và `isa21` Q3 = 426.9 tỷ. Số liệu phù hợp với một đợt huy động/chuyển nhượng vốn tại công ty con (suy luận từ biến động bảng cân đối, **chưa kiểm chứng thuyết minh BCTC**). Hệ quả: `D/E` hợp nhất giảm 1.89x → **1.05x** và `P/B` hợp nhất bị thấp giả tạo nếu không loại CĐTS (xem 2.4).
4. **Chính sách cổ tức:** 2 đợt × **1,000 VND** (`2026-07-29`, `2026-10-07`) = 2,000 VND/CP (~`2.97%` giá `67,300`; ~2,951 tỷ, payout ~42% LNST CĐ mẹ FY2025). Đợt `2026-10-07` thuộc Q4/2026 nên sẽ giảm tiền/VCSH kỳ sau ~1,476 tỷ.

### 2.4. Định giá (Loại trừ Lợi ích CĐ thiểu số — ex-MI), Sự kiện Doanh nghiệp & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = 11,180.0 tỷ / 1,475.69M = 7,576 VND` → `P/E (ex-MI) = 67,300 / 7,576 =` **8.88x** *(Vietcap Q3/2026: `9.32x`; nếu dùng `isa20` gộp CĐTS: `8.48x` — bị thấp giả tạo)*.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares = 47,214.8 tỷ / 1,475.69M = 31,995 VND` → `P/B (ex-MI) = 67,300 / 31,995 =` **2.10x** *(Vietcap `2.20x`; **nếu tính gộp CĐTS**: BVPS 35,505 → `P/B 1.90x`, thấp giả tạo ~10% vì `bsa210` = 9.89% VCSH)*.
- **So sánh lịch sử định giá (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (Q3/2026 Vietcap) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 6.24x | 15.28x | 532.39x* | 34.73x | 14.71x | 17.74x (bỏ FY2023) | **9.32x** |
| `P/B` | 1.50x | 2.62x | 3.82x | 4.66x | 3.17x | 3.15x | **2.20x** |
| `EV/EBITDA` | 5.80x | 7.28x | 28.78x* | 21.68x | 14.32x | 12.27x (bỏ FY2023) | **9.65x** |

  *\*FY2023 `P/E`/`EV/EBITDA` bị méo do lợi nhuận đáy (LNST CĐ mẹ 167.7 tỷ) — loại khỏi trung bình.* Tại `67,300`: `P/E ex-MI 8.88x` thấp hơn ~**50%** TB 5 năm (17.74x) và chỉ cao hơn đáy FY2021 (6.24x); `P/B ex-MI 2.10x` thấp hơn ~**33%** TB 5 năm (3.15x) và đỉnh 4.66x (FY2024). `EV/EBITDA` ước tính **5.36x** (EV = `99,313.9 − 31,996.9 + 5,180.5 = 72,497.5` tỷ; Vietcap dùng định nghĩa/giá cuối kỳ khác nên cho `9.65x` — giữ `9.65x` làm tham chiếu thận trọng).
- **Sự kiện doanh nghiệp (`corporate_events`, từ 2021):**

| Ngày GDKHQ | Loại | Nội dung |
| :--- | :--- | :--- |
| `2026-10-07` | Cổ tức tiền mặt | Đợt 2/2025 — **1,000 VND/CP** |
| `2026-07-29` | Cổ tức tiền mặt | Đợt 1/2025 — **1,000 VND/CP** |
| `2026-07-10` | Phát hành ESOP | **0.5%** cho CBCNV |
| `2025-07-24` | Cổ tức tiền mặt | Cả năm 2024 — **1,000 VND/CP** |
| `2025-04-18` | Phát hành ESOP | **1.23%** cho CBCNV |
| `2024-06-28` | Cổ tức tiền mặt | Cả năm 2023 — **500 VND/CP** |
| `2023-07-27` | Cổ tức tiền mặt | Cả năm 2022 — **500 VND/CP** |
| `2022-06-16` / `2022-06-07` | Cổ tức CP / tiền mặt | **100%** cổ phiếu (số CP 732M → ~1,463M) + **1,000 VND** tiền mặt (năm 2021) |
| `2022-03-26`, `2021-04-01`, `2021-01-11` | ESOP | Phát hành cho CBCNV (tỷ lệ không ghi nhận trong bảng) |
| `2021-08-30` | Cổ tức CP + tiền mặt | **50%** cổ phiếu + **500 VND** tiền mặt (năm 2020) |

  *Lưu ý kỹ thuật:* Trong cửa sổ MA/52W/Volume Profile hiện tại chỉ có **cổ tức tiền mặt 1,000 VND (~1.4% giá) ngày `2026-07-29` và `2026-10-07`** và ESOP 0.5% — tác động điều chỉnh giá nhỏ, không làm méo cụm Volume Profile. Đợt chia 100% CP (`2022-06-16`) làm số CP FY2021 (732M) không so sánh trực tiếp với các năm sau (chỉ ảnh hưởng chỉ số trên mỗi CP).
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **67 quỹ** cổ phiếu/ETF nắm giữ **184.87 triệu CP** (~**13,059.7 tỷ VND**, tương đương ~**12.5%** số CP lưu hành), tỷ trọng TB **6.43%**, cao nhất **15.07%**.
  - Tiêu biểu: `VINACAPITAL-VEOF`, `VINACAPITAL-VESAF`, `VCBF-BCF`, `VCBF-TBF`, `DCDS`, `E1VFVN30`, `FUEVFVND`, `FUEMAVND`, `K-VIETNAM`, `SSIEF`, `MAFEQI`, `LGVF` — phủ rộng cả quỹ chủ động và ETF nội.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `MWG` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **67,300** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 69,330 / 72,106 / 72,031 / 74,641 | 1,659 / 1,700 / 1,740 / 1,768 | MWG **dưới cả 4 đường MA**: `MA20` **-2.93%**, `MA50` **-6.67%**, `MA100` **-6.57%**, `MA200` **-9.83%** |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 91,729 / 60,731 | 1,933 / 1,586 | Drawdown **-26.63%** từ đỉnh 52W, cách đáy 52W **+10.82%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **41.38** | 59.37 | Trung tính yếu (tính đến `2026-12-21`) |
| `ATR(14)` / Biến động 1 năm | **1,529 VND (2.27%)** / **33.39%** | 23 pts (1.41%) / 19.61% | Biến động cao hơn thị trường ~1.7 lần |
| Lợi suất `1W` / `1M` / `3M` | -0.56% / -3.30% / -2.41% | -0.86% / -4.57% / -9.06% | 1W +0.30pp, 1M +1.27pp, **3M +6.65pp** so với VNINDEX |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | -10.29% / -21.65% / -15.54% / +69.82% | -12.88% / -9.29% / -3.60% / +45.28% | 6M -0.18pp (ngang), YTD **-10.93pp**, 1Y **-9.54pp**, **3Y +26.47pp** |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` | **+0.41 / -1.87 / +3,157.46 tỷ** | -14,462 / -44,341 / -135,231 tỷ | Mua ròng mạnh trong năm (`+3,157.5 tỷ`), gần như **trung tính 60 phiên gần nhất** (`20/20`, `60/60`, `250/250` phiên đủ dữ liệu) |
| Thanh khoản TB 20D / 60D | 3.74M CP (175.38 tỷ) / 3.99M CP (192.66 tỷ) | — | Thanh khoản 20D thấp hơn 60D ~9% |

*Lợi suất tính từ `close` chưa điều chỉnh; trong 3 năm chỉ có cổ tức tiền mặt và ESOP nhỏ gần đây (không có chia CP sau 2022) nên sai lệch không đáng kể.*

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-21`)

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 70,296 | **75,343** | 76,270 | 74,416–76,064 (26.09%); 72,768–73,798 (13.46%); 72,356–72,562 (2.48%) | **67,000–68,236 (4.41%)**; 76,476–77,300 (3.32%) | Toàn bộ `VAL–VAH` nằm trên giá `67,300`; giá đang rơi vào vùng **`LVN` mỏng 67.0–68.2k**, kháng cự lõi sát `MA200` (`74,641`) |
| **120D** | 69,547 | **72,301** | 75,791 | 68,812–76,158 (80.94%) | **60,731–67,343 (6.46%)**; 77,260–79,097 (1.57%) | 80.94% KL 6 tháng dồn vào vùng `68.8–76.2k` (`POC` trùng `MA50`/`MA100` ~72.1k); dưới `67.3k` là khoảng trống `LVN` rộng |
| **250D (1Y)** | 68,791 | **75,920** | 83,669 | 71,270–77,470 (36.72%); 81,810–85,529 (20.56%); 78,710–79,330 (2.97%) | **60,731–68,171 (3.13%)**; 87,389–88,009 (0.99%); 91,109–91,729 (0.47%) | Hai cụm kẹp hàng lớn phía trên (`71.3–77.5k` và `81.8–85.5k`); vùng `60.7–68.2k` là **`LVN` siêu mỏng** |
| **500D (2Y)** | 61,070 | **75,920** | 85,980 | 72,567–80,232 (29.90%); 56,279–59,154 (9.60%); 81,190–84,064 (9.22%); 61,070–62,028 (3.11%) | 43,824–52,447 (2.87%); 89,812–91,729 (1.31%); 86,938–87,896 (0.70%) | Giá `67,300` nằm **trong Value Area 2 năm** (`61.1–86.0k`) nhưng dưới `POC` (`75,920`); hỗ trợ `HVN` sâu tại `61.1–62.0k` |

**Nhận xét cấu trúc cung–cầu tại `2026-12-21`:** Giá đóng cửa **`67,300`** nằm **dưới `VAL` của cả 3 khung ngắn–trung hạn (`60D: 70,296`, `120D: 69,547`, `250D: 68,791`)** và chỉ còn nằm trong Value Area khung 500D (`61,070–85,980`). Phía dưới giá hiện tại là **dải `LVN` mỏng kéo dài từ `60,731 → 68,171` (chỉ ~3.1–6.5% KL)** → nếu thủng mốc `67,000` rất dễ trượt nhanh về vùng `HVN` đáy 500D (`61,070–62,028`). Ngược lại, phía trên từ **`68,800 → 76,200`** là **bức tường `HVN` cực dày** (tập trung `POC 120D` `72,301` và `POC 60D/250D/500D` `75,343–75,920`).

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-08` → `2026-12-21`)

| Ngày | Mở–Cao–Thấp–Đóng | KL (triệu CP) | GTGD (tỷ) | Ngoại ròng (tỷ) |
| :--- | :---: | ---: | ---: | ---: |
| `2026-12-08` | 68,800–70,000–68,300–**69,100** | 3.34 | 221.92 | -0.12 |
| `2026-12-09` | 69,100–71,100–68,100–**70,800** | 3.23 | 225.54 | -1.41 |
| `2026-12-10` | 70,900–71,000–70,000–**70,700** | 2.49 | 95.13 | +1.19 |
| `2026-12-11` | 70,100–70,600–69,300–**69,300** | 1.53 | 101.51 | +0.13 |
| `2026-12-14` | 69,900–70,400–69,300–**70,100** | 1.86 | 113.21 | **+1.39** |
| `2026-12-15` | 70,000–70,700–69,800–**70,400** | 3.41 | 155.96 | +0.04 |
| `2026-12-16` | 70,000–71,400–69,500–**70,400** | 2.81 | 186.77 | -0.04 |
| `2026-12-17` | 70,500–70,800–69,600–**69,600** | 5.48 | 128.30 | **-1.20** |
| `2026-12-18` | 69,700–70,300–68,800–**69,300** | 2.45 | 129.15 | 0.00 |
| `2026-12-21` | 69,700–69,700–67,300–**67,300** | 3.67 | 134.09 | -0.48 |

- **Dòng tiền khối ngoại 10 phiên:** Tổng khối ngoại **bán ròng rất nhẹ `-0.52 tỷ VND`** (`10/10` phiên đủ dữ liệu), nổi bật nhất chỉ có phiên gom **`+1.39 tỷ` (`12-14`)**, `+1.19 tỷ` (`12-10`) và phiên xả **`-1.41 tỷ` (`12-09`)**, **`-1.20 tỷ` (`12-17`)** → áp lực giảm giá chủ yếu đến từ cung nội, khối ngoại gần như đứng ngoài / cân bằng ở vùng `67–71k`.
- **Mất `MA20` và quay lại kiểm định đáy ngắn hạn (`12-17` → `12-21`):** Sau khi không vượt được `71,400` (`12-16`), MWG giảm 3 phiên liên tiếp (`69,600 → 69,300 → 67,300`), đóng cửa đúng đáy phiên `67,300 VND` (cắt xuống dưới `MA20` `69,330`). GTGD khớp lệnh duy trì ở mức trung bình thấp (`128.30 → 134.09 tỷ`), chưa thấy tín hiệu bán tháo hoảng loạn hay lực cầu hấp thụ dứt khoát từ khối ngoại (`-0.48 tỷ` ngày `12-21`).
- **Kết luận VSA tại `2026-12-21`:** Giá đang kiểm định lại biên trên vùng `LVN` mỏng (`67,000–68,200`) và hỗ trợ `67,000–67,500`; cần quan sát lực cầu đỡ vùng này trước khi giải ngân, và cần phiên bứt phá với **KL ≥ 5–6M CP vượt `72,000–72,900`** (qua `POC 120D`) để xác nhận xu hướng hồi.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`68,000 – 70,000`** (`MA20` 69,840; đáy `12-11` 69,300); hỗ trợ sâu **`67,000 – 67,500`** (đáy phiên Demand `12-04`/`12-03`).
- **Vùng kháng cự ngắn / Điểm kích hoạt Breakout:** **`72,000 – 76,300`** (`MA100` 72,385 + `MA50` 72,560 + POC 120D 71,950–72,895 + POC 60D/`MA200` 75,755–76,271). Vượt `72,900` với KL ≥ 5M CP là tín hiệu đầu tiên.
- **Mục tiêu trung hạn (Target):** **`78,450 – 80,045`** (`POC 250D`), mở rộng **`84,830 – 88,020`** (cụm HVN kẹp hàng cũ).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng **`67,000`** (đáy Demand) là cảnh báo sớm; thủng **`62,500`** (đáy 52W) kèm khối lượng lớn là hủy cấu trúc.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:**
   (i) **Dòng tiền kinh doanh:** `CFO` TTM 2,432 tỷ chỉ bằng 0.22x LNST CĐ mẹ, Q3/2026 âm -531 tỷ — cần Q4/2026 (mùa cao điểm) hồi phục dương mạnh để xác nhận chất lượng lợi nhuận;
   (ii) **Giao dịch vốn bất thường & CĐTS:** `bsa210` 576 → 5,181 tỷ, `isa21` Q3 = 427 tỷ làm LNST CĐ mẹ QoQ -6.3% dù LNST hợp nhất tăng; cần theo dõi thuyết minh để hiểu tỷ lệ sở hữu và dòng cổ tức công ty con;
   (iii) **Độ nhạy sức mua nội địa** và cạnh tranh ngành bán lẻ ICT/CE; biên EBIT 6.31% vẫn mỏng, chỉ cần giảm 1pp là LNST giảm ~16%;
   (iv) **Biến động cao** (vol 1Y 33.4%, ATR 2.09%) và hiệu suất tụt hậu VNINDEX YTD -10.9pp, 1Y -9.5pp;
   (v) Kỹ thuật: cụm cung dày **72–76.3k** ngay phía trên và hỗ trợ khối lượng mỏng bên dưới.
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN GIỮ `CORE` (10% sleeve Core)** — `ROE` cao nhất rổ Core (**29.65%**), tiền ròng ~32 nghìn tỷ (32.2% vốn hóa), LNST TTM +58.9%, `P/E ex-MI 8.88x` / `P/B ex-MI 2.10x` thấp hơn TB 5 năm 33–50%. **Theo dõi giữ vùng `67,000–70,000`**, bổ sung khi xác nhận vượt `72,900` kèm thanh khoản; không tăng tỷ trọng quá mục tiêu cho đến khi `CFO` Q4/2026 chứng minh chuyển hóa tiền.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/E (ex-MI) 8.88x`, `P/B (ex-MI) 2.10x`, `EV/EBITDA 5.36x` (giá `67,300`); vùng gom `67,000–70,000` | **Active (`CORE`)** | Đồng bộ chuẩn giá đóng cửa `2026-12-21`, `% MA`, `RSI(14)`, `ATR(14)` và VSA 10 phiên; `bsa210 = 5,180.5 tỷ` (9.89%), tiền ròng `31,997 tỷ`; theo dõi Q4/2026: `CFO` dương trở lại, thuyết minh giao dịch vốn công ty con, biên EBIT ≥ 6% |
