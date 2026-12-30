# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — HPG

> **Mã cổ phiếu:** `HPG` — Công ty Cổ phần Tập đoàn Hòa Phát (Hoa Phat Group)
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Thép, Sản xuất công nghiệp nặng)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Chân dung hành vi Pure P&V (`analytics.v_stock_profiles_latest`, `2026-12-25`):** `TIGHT_SUPPLY_CONTROLLED` *(fallback ngoài 4 rổ ngành chuẩn)* | **`DEFENSIVE`** | `Shift: NO`
> **Ngày lập báo cáo:** `2026-12-21` (bổ sung Pure P&V Stock Profile: `2026-12-30`)

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **19,350 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **8,442.96 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-21` | **163,371.3 tỷ VND** | `19,350 × 8,442.96M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **216,450.4 / 27,446.4 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isa3`, `isa22`) |
| `P/E` (ex-MI) / `P/B` (ex-MI) | **5.95x / 1.10x** | EPS TTM (ex-MI) **3,251 VND**; BVPS Q3/2026 (ex-MI) **17,624 VND** (`bsa210 = 772.9 tỷ`, 0.52% VCSH) |
| `EV/EBITDA` (Q3/2026 Vietcap / ước tính tại `19,350`) | **6.37x / 5.30x** | `statistics.evToEbitda`; tính lại = (vốn hóa `163,371.3` + nợ ròng `59,609.9` + `bsa210` `772.9`) / `EBITDA` TTM `42,231.0` |
| Thanh khoản TB 20 phiên / 60 phiên | **313.64 / 366.09 tỷ VND/phiên** | `market_prices_daily.total_match_value` (rất cao, đạt chuẩn ≥ 10–20 tỷ) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **74 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` (**nhiều nhất rổ Core**) |

**Luận điểm cốt lõi:**
HPG đang ở **điểm rơi của chu kỳ sản lượng – lợi nhuận** sau giai đoạn đầu tư nặng (dự án Dung Quất 2): `CIP` giảm từ đỉnh **63,656 tỷ (FY2024)** về **16,113 tỷ (Q3/2026)**, doanh thu TTM vượt **216 nghìn tỷ** (+38.6% so với FY2025), LNST CĐ mẹ TTM đạt **27,446 tỷ (+77.6% vs FY2025)**, `ROE` lên **19.69%** và `FCF` TTM đảo chiều dương **+13,008 tỷ VND**. Đối nghịch với cơ bản, thị giá chiết khấu **-27.02%** (đã điều chỉnh) từ đỉnh 52 tuần về vùng định giá thấp (`P/E ex-MI = 5.95x`, `P/B ex-MI = 1.10x`), trong khi khối ngoại **mua ròng +5,054 tỷ trong 1 năm**. Điểm cần cân nhắc: `Net Debt / EBITDA` vẫn **1.41x** (nợ vay 105,737 tỷ) và tính chu kỳ cao của giá thép.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 149,679.8 | 141,409.3 | 118,953.0 | 138,855.1 | 156,116.1 | 52,900.8 | 55,158.9 | 62,214.2 | **216,450.4** |
| Lợi nhuận gộp (`isa5`) | 41,108.4 | 16,763.4 | 12,937.8 | 18,497.5 | 24,497.8 | 8,365.1 | 10,487.8 | 11,922.5 | **37,172.1** |
| EBIT (`statistics.ebit`) | 37,664.1 | 13,078.2 | 9,669.2 | 14,614.7 | 20,427.6 | 22,722.7* | 25,743.0* | 30,579.7* | **30,579.7** |
| EBITDA (`statistics.ebitda`) | 43,740.6 | 19,850.3 | 16,443.2 | 21,530.4 | 28,898.3 | 32,246.0* | 36,500.4* | 42,231.0* | **42,231.0** |
| Chi phí lãi vay (`isa8`) | -2,525.8 | -3,083.6 | -3,585.1 | -2,287.4 | -3,114.9 | -1,333.4 | -1,519.6 | -1,774.0 | **-5,863.6** |
| LNST hợp nhất (`isa20`) | 34,521.0 | 8,444.4 | 6,800.4 | 12,020.0 | 15,514.9 | 9,055.9 | 6,424.5 | 8,265.5 | **27,634.2** |
| LNST CĐ mẹ (`isa22`) | 34,478.1 | 8,483.5 | 6,835.1 | 12,021.4 | 15,453.2 | 8,994.0 | 6,371.0 | 8,217.3 | **27,446.4** |

*\*Ghi chú kiểm chứng: Với các kỳ quý, `ebit`/`ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (RATIO_TTM)**. Q4/2025 đứng riêng: doanh thu 46,176.5; LN gộp 6,396.7; lãi vay -1,236.5; LNST CĐ mẹ 3,864.1 tỷ.*

**Nhận xét tăng trưởng:**
- **Chu kỳ 2021 → 2023:** Doanh thu giảm từ đỉnh 149,680 tỷ (FY2021) xuống đáy 118,953 tỷ (FY2023, -15.9% YoY). LNST CĐ mẹ sụp từ **34,478 tỷ** (đỉnh giá thép FY2021) xuống 8,484 tỷ (FY2022, -75.4%) và 6,835 tỷ (FY2023, -19.4%) — biên LN gộp rơi từ 27.46% xuống 10.88%.
- **Phục hồi 2024–2025:** FY2024 doanh thu +16.7%, LNST CĐ mẹ **+75.9%** (12,021 tỷ); FY2025 doanh thu +12.4% (156,116 tỷ), LNST CĐ mẹ **+28.5%** (15,453 tỷ).
- **Bứt phá 9T/2026:** Doanh thu 9T/2026 đạt **170,274 tỷ (+54.9% so với 9T/2025 = 109,940 tỷ)**; LNST CĐ mẹ 9T/2026 đạt **23,582 tỷ (+103.5% so với 9T/2025 = 11,589 tỷ)**. *(9T/2025 suy ra từ FY2025 trừ Q4/2025.)*
- **QoQ 2026:** Q1 doanh thu +14.6% QoQ, LNST CĐ mẹ **+132.8% QoQ** (8,994 tỷ; biên ròng quý 17.0% — cao bất thường so với 11.6–13.2% ở Q2–Q3, cần đối chiếu thuyết minh nguồn thu khác); Q2 doanh thu +4.3%, LNST -29.2% QoQ; Q3 doanh thu +12.8% (**62,214 tỷ — quý cao nhất lịch sử dữ liệu**), LNST +29.0% QoQ.
- TTM Q3/2026 đưa EBITDA lên **42,231 tỷ** (+46.1% so với FY2025: 28,898 tỷ) — gấp 2.6 lần đáy FY2023 (16,443 tỷ).

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 27.46% | 11.85% | 10.88% | 13.32% | 15.69% | 16.01% | 16.44% | **17.17%** |
| Biên EBIT (`ebitMargin`) | 25.16% | 9.25% | 8.13% | 10.53% | 13.08% | 13.26% | 13.50% | **14.13%** |
| Biên ròng (`afterTaxProfitMargin`) | 23.06% | 5.97% | 5.72% | 8.66% | 9.94% | 12.38% | 12.26% | **12.77%** |
| `ROE` | 45.97% | 9.09% | 6.88% | 11.07% | 12.69% | 16.39% | 17.38% | **19.69%** |
| `ROA` | 22.26% | 4.87% | 3.82% | 5.83% | 6.41% | 8.39% | 8.91% | **10.17%** |
| `ROIC` | 25.45% | 8.49% | 5.75% | 7.40% | 9.14% | 9.86% | 10.72% | **11.98%** |
| `DSO` (ngày thu tiền) | 10.9 | 10.2 | 13.7 | 13.6 | 17.9 | 20.3 | 20.5 | **19.8** |
| `DIO` (ngày tồn kho) | 115.6 | 114.4 | 121.1 | 122.6 | 137.4 | 121.1 | 113.3 | **101.4** |
| `DPO` (ngày trả tiền) | 62.7 | 51.0 | 48.5 | 53.1 | 63.4 | 52.4 | 53.5 | **50.4** |
| Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`)* | 63.8 | 73.6 | 86.4 | 83.0 | 91.9 | 89.0 | 80.3 | **70.8** |

*\*Ghi chú kiểm chứng: Tính chuẩn theo `CCC = DSO + DIO - DPO` từ số `daySaleOutstanding`, `daysInventoryOutstanding`, `daysPayableOutstanding` trên Supabase (thay cho `statistics.cashCycle` của Vietcap, ví dụ Q3/2026 là `171.0` ngày).*

**Nhận xét:**
- **Biên gộp đang đi lên 5 kỳ liên tiếp** từ đáy 10.88% (FY2023) lên **17.17%** (TTM Q3/2026); tính riêng quý, biên gộp Q3/2026 là **19.16%** (11,922.5 / 62,214.2) so với 13.85% ở Q4/2025 — dấu hiệu lợi thế chi phí của Dung Quất 2 và giá bán cải thiện (spread thép – nguyên liệu).
- `ROE` 19.69% (TTM) đã vượt xa mức FY2025 (12.69%) và FY2022–2024 (6.9–11.1%); chỉ thấp hơn mức bất thường FY2021 (45.97%, đỉnh giá thép).
- **Vòng quay vốn lưu động cải thiện mạnh:** `DIO` giảm từ đỉnh 137.4 ngày (FY2025) về **101.4 ngày**, **`CCC` (`DSO + DIO − DPO`)** thu hẹp từ 91.9 → **70.8 ngày** (giảm 21 ngày so với cuối 2025). `DSO` tăng nhẹ (10–20 ngày) nhưng vẫn rất thấp — đặc thù bán hàng thu tiền nhanh.

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 178,236.4 | 170,335.5 | 187,782.6 | 224,489.7 | 257,899.2 | **283,449.8** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 90,780.6 | 96,112.9 | 102,836.4 | 114,647.5 | 131,220.0 | **149,568.4** |
| Lợi ích CĐ không kiểm soát (`bsa210`) | 154.8 | 105.6 | 65.8 | 291.0 | 2,039.0 | **772.9** |
| **VCSH cổ đông công ty mẹ (`bsa78 - bsa210`)** | 90,625.8 | 96,007.3 | 102,770.6 | 114,356.5 | 129,181.0 | **148,795.5** |
| Tiền + Đầu tư ngắn hạn (`bsa2+bsa5`) | 40,707.6 | 34,592.8 | 34,429.3 | 25,862.3 | 27,785.3 | **46,126.8** |
| Tổng nợ vay (`bsa56+bsa71`) | 57,212.5 | 57,900.4 | 65,381.0 | 82,963.1 | 92,174.2 | **105,736.7** |
| **Nợ vay ròng (Net Debt)** | 16,504.9 | 23,307.6 | 30,951.7 | 57,100.8 | 64,388.9 | **59,609.9** |
| `Net Debt / EBITDA` | 0.38x | 1.17x | 1.88x | 2.65x | 2.23x | **1.41x** |
| XDCB dở dang (`CIP`, `bsa188`) | 8,289.3 | 13,334.3 | 26,052.6 | **63,655.9** | 10,721.1 | **16,113.3** |
| `D/E` (tổng nợ phải trả/VCSH) | 0.96x | 0.77x | 0.83x | 0.96x | 0.97x | **0.90x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 0.63x | 0.60x | 0.64x | 0.72x | 0.70x | **0.71x** |
| Thanh toán hiện hành / nhanh | 1.28 / 0.41 | 1.29 / 0.29 | 1.16 / 0.32 | 1.15 / 0.19 | 1.10 / 0.25 | **1.11 / 0.65†** |
| `CFO` (`cfa18`) | 26,720.9 | 12,277.6 | 8,643.0 | 6,608.3 | 17,365.9 | **29,500.6 (TTM)** |
| `Capex` (`cfa19`) | -11,621.5 | -17,887.5 | -17,373.9 | -35,495.0 | -25,748.3 | **-16,492.7 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | +15,099.4 | -5,609.9 | -8,730.9 | **-28,886.7** | -8,382.4 | **+13,007.9 (TTM)** |
| Chi phí lãi vay (`isa8`) | -2,525.8 | -3,083.6 | -3,585.1 | -2,287.4 | -3,114.9 | **-5,863.6 (TTM)** |
| **Khả năng trả lãi (`ICR = EBIT / |Lãi vay|`)** | 14.91x | 4.24x | 2.70x | 6.39x | 6.56x | **5.22x** |

*†Vietcap tính `quickRatio` kỳ năm và kỳ quý theo định nghĩa khác nhau (cùng thời điểm 31/12/2025: 0.25 vs 0.54), nên `0.65` của Q3/2026 chỉ so sánh được với các quý 2026 (Q1 0.70, Q2 0.61), không so trực tiếp với cột FY.*

**Điểm nhấn quan trọng:**
1. **Chuyển pha dòng tiền:** Sau 4 năm `FCF` âm (FY2022–FY2025 tích lũy **-51,610 tỷ**, riêng FY2024 `-28,887 tỷ` do Capex 35,495 tỷ), `FCF` TTM đã đảo chiều **+13,008 tỷ**; Q3/2026 đơn lẻ `FCF = +6,211 tỷ` (CFO 8,295 − Capex 2,084). `CFO / LNST CĐ mẹ` TTM = **1.07x** — chất lượng lợi nhuận tiền thật tốt.
2. **Chu kỳ Capex đi qua đỉnh:** `CIP` giảm 83% từ đỉnh FY2024 (63,656 → 10,721 tỷ cuối 2025) khi dự án được ghi tăng tài sản cố định, sau đó nhích lên **16,113 tỷ** (Q3/2026) — vẫn còn Capex quý đáng kể (Q2/2026: -7,034 tỷ) nên `FCF` theo quý có thể dao động (Q2/2026 `-1,209 tỷ`).
3. **Đòn bẩy giảm dần từ đỉnh:** `Net Debt / EBITDA` giảm từ 2.65x (FY2024) → **1.41x**, nhờ EBITDA tăng vọt và tiền & ĐTNH tích lũy lên **46,127 tỷ**. `ICR` TTM **5.22x** (an toàn) dù lãi vay TTM tăng lên 5,864 tỷ do dư nợ vay tuyệt đối tăng (105,737 tỷ, +14.7% so với FY2025).
4. **Lợi ích CĐTS không đáng kể:** `bsa210` chỉ 0.52% VCSH (772.9 tỷ; đỉnh 2,039 tỷ cuối FY2025); `isa21` TTM = **187.8 tỷ** (0.7% LNST hợp nhất) → chênh lệch ex-MI rất nhỏ.
5. **Chính sách cổ tức (`corporate_events`):** Chi trả cổ tức bằng tiền mặt nhỏ (500 VND/CP) + cổ tức/thưởng bằng cổ phiếu hằng năm — chi tiết ở mục 2.4.

### 2.4. Định giá (Loại trừ Lợi ích CĐ thiểu số — ex-MI), Sự kiện Doanh nghiệp & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = 27,446.4 tỷ / 8,442.96M = 3,251 VND` → `P/E (ex-MI) = 19,350 / 3,251 =` **5.95x** *(Vietcap Q3/2026: `6.17x`)*.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares = 148,795.5 tỷ / 8,442.96M = 17,624 VND` → `P/B (ex-MI) = 19,350 / 17,624 =` **1.10x** *(Vietcap `1.14x`; tính gộp CĐTS: BVPS 17,716 → `P/B 1.09x`, chênh lệch không đáng kể)*.
- **So sánh lịch sử định giá (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (Q3/2026 Vietcap) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 2.41x* | 19.25x | 23.86x | 14.34x | 10.06x | 13.98x (16.88x bỏ FY2021) | **6.17x** |
| `P/B` | 0.89x | 1.69x | 1.51x | 1.48x | 1.19x | 1.35x | **1.14x** |
| `EV/EBITDA` | 2.63x* | 10.68x | 12.66x | 11.38x | 8.23x | 9.12x (10.74x bỏ FY2021) | **6.37x** |

  *\*FY2021 là đỉnh lợi nhuận chu kỳ thép nên bội số rất thấp (không đại diện).* Tại `19,350`: `P/E ex-MI 5.95x` chiết khấu ~**65%** so với trung bình 5 năm đã loại FY2021 (16.88x); `P/B ex-MI 1.10x` thấp hơn ~19% so với TB 5 năm và sát đáy dải (0.89–1.69x); `EV/EBITDA` ước tính **5.30x** (EV = `163,371.3 + 59,609.9 + 772.9 = 223,754.1` tỷ; Vietcap 6.37x dùng giá cuối kỳ cao hơn).
- **Sự kiện doanh nghiệp (`corporate_events`, từ 2021):**

| Ngày GDKHQ | Loại | Nội dung |
| :--- | :--- | :--- |
| `2026-05-25` | Cổ tức bằng cổ phiếu | Tỷ lệ **10%** (trạng thái `PENDING` trong bảng, số CP Q1/2026 đã tăng lên 8,443M) |
| `2026-05-11` | Cổ tức tiền mặt | Cả năm 2025 — **500 VND/CP** (~2.58% so với giá `19,350`) |
| `2025-06-26` | Cổ tức bằng cổ phiếu | Tỷ lệ **20%** |
| `2024-05-23` | Thưởng cổ phiếu | Tỷ lệ **10%** |
| `2022-06-17` | Cổ tức bằng cổ phiếu + tiền mặt | **30%** CP + **500 VND** tiền mặt (năm 2021) |
| `2021-05-31` | Cổ tức bằng cổ phiếu + tiền mặt | **35%** CP + **500 VND** tiền mặt (năm 2020) |

  *Lưu ý kỹ thuật:* Các đợt chia cổ phiếu (đặc biệt **10% ngày `2026-05-25`** và **20% ngày `2025-06-26`**) nằm trong cửa sổ 52 tuần/250 phiên. Nếu đỉnh 52W `29,700` và cụm Volume Profile 250D hình thành **trước** ngày GDKHQ mà không được điều chỉnh, thì mức drawdown thực (điều chỉnh) nhỏ hơn -33.00% (nếu đỉnh trước 2026-05-25: `29,700 / 1.1 ≈ 27,000` → **~-26.3%**) và các lợi suất 1Y/3Y (+6.23% 3Y) bị ước lượng thấp. Các đợt 2025–2026 đồng thời giải thích số CP tăng 6,396M → 7,676M → 8,443M.
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **74 quỹ** cổ phiếu/ETF nắm giữ **875.79 triệu CP** (~**17,631.4 tỷ VND**, tương đương ~**10.4%** số CP lưu hành), tỷ trọng TB **6.19%**, cao nhất **18.91%**.
  - Tiêu biểu: `VINACAPITAL-VEOF`, `VINACAPITAL-VESAF`, `VCBF-TBF`, `DCDS`, `FUEVN100`, `FUEVN50G`, `E1VFVN30`, `MSCI VN`, `XTRACKERS VIETNAM SWAP UCITS ETF`, `VNM-ETF` — đủ cả nhóm quỹ chủ động nội, ETF nội và ETF ngoại. Đây là mã **đồng thuận cao nhất rổ Core**, thanh khoản tổ chức rất sâu.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `HPG` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **19,350** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 19,952 / 20,551 / 20,939 / 22,325 | 1,659 / 1,700 / 1,740 / 1,768 | HPG dưới cả 4 đường: `MA20` **-3.02%**, `MA50` **-5.84%**, `MA100` **-7.59%**, `MA200` **-13.33%** |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 26,514 / 19,350 | 1,933 / 1,586 | Drawdown **-27.02%** từ đỉnh 52W, cách đáy 52W **+0.00%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **32.73** | 59.37 | Sát vùng quá bán (tính đến `2026-12-21`) |
| `ATR(14)` / Biến động 1 năm | **379 VND (1.96%)** / **26.19%** | 23 pts (1.41%) / 19.61% | Biên độ nén chặt; biến động năm cao hơn thị trường (đặc trưng thép chu kỳ) |
| Lợi suất `1W` / `1M` / `3M` | -0.50% / -5.46% / **-6.13%** | -0.86% / -4.57% / -9.06% | 1W **+0.36pp**, 1M -0.89pp, **3M +2.93pp** so với VNINDEX |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | -18.01% / -17.90% / -18.82% / +4.61% | -12.88% / -9.29% / -3.60% / +45.28% | Tụt hậu 6M **-8.85pp**, YTD -8.45pp, 1Y **-13.61pp**, 3Y **-41.19pp** |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` | **+284.85 / +681.88 / +4,859.93 tỷ** | -14,462 / -44,341 / -135,231 tỷ | **Mua ròng xuyên suốt 3 khung** trong khi toàn thị trường bị bán ròng mạnh |
| Thanh khoản TB 20D / 60D | 17.67M CP (313.64 tỷ) / 19.90M CP (366.09 tỷ) | — | Thanh khoản 20D thấp hơn 60D ~14% → áp lực bán đang hạ nhiệt |

**Chân dung Hành vi Pure P&V (`analytics.v_stock_profiles_latest`, chốt `2026-12-25`):**
* **Đặc trưng dòng tiền & độ sâu thị trường:** HPG mang rõ dấu ấn của một **cổ phiếu vốn hóa lớn được dòng tiền tổ chức và rổ chỉ số nắm giữ chủ đạo**. Giao dịch diễn ra liên tục, đồng pha cao với nhịp thị trường chung, sổ lệnh đủ dày để hấp thụ các lệnh quy mô lớn mà ít gây trượt giá đột ngột — khác hẳn với nhóm cổ phiếu thanh khoản mỏng hay giao dịch kiểu "ngủ đông – bùng nổ". *(Lưu ý về nhãn hệ thống: vì HPG hiện không nằm trong 4 rổ ngành đối chứng chuẩn nên thuật toán fallback gắn nhãn `TIGHT_SUPPLY_CONTROLLED`; khi đọc thực chất không nên hiểu HPG là cổ phiếu "bo cung" hay mất thanh khoản.)*
* **Tính cách biến động & hành vi phòng thủ tương đối:** Trên khung dài hạn, HPG thuộc nhóm **`DEFENSIVE`** — phản ứng ít gay gắt hơn thị trường chung cả ở chiều tăng lẫn chiều giảm, ít xuất hiện các phiên tăng trần/giảm sàn đột biến. Trong nhịp thị trường xấu (`RISK_OFF`), cổ phiếu có xu hướng **chịu lực đỡ tốt hơn nhóm đầu cơ chu kỳ**, dù đà hồi phục thường đi chậm và cần sự đồng thuận của dòng tiền lớn thay vì kéo thốc.
* **Trạng thái hành vi ngắn hạn (`Shift: NO`):** Trong 20 phiên gần đây, HPG **chưa xuất hiện cú sốc đổi tính cách** — thanh khoản có hạ nhiệt theo bối cảnh chung nhưng biên độ dao động vẫn nằm trong biên bình thường của chính cổ phiếu. Điều này cho thấy nhịp giảm vừa qua mang tính **điều chỉnh theo áp lực cung chung và chu kỳ thị trường**, chưa phải sự rút chạy hoảng loạn hay gãy cấu trúc thanh khoản.
* **Hàm ý thực thi cho `neo-fund`:** Với cấu trúc dòng tiền tổ chức sâu và hành vi ổn định, **rủi ro kẹt hàng khi thoát lệnh ở mức thấp**. Rủi ro chính nằm ở **tính chu kỳ cơ bản và vùng cung kẹp hàng phía trên**, không phải rủi ro thao túng cung–cầu ngắn hạn; phù hợp để tích lũy/tái cân bằng chia nhịp trong rổ `CORE`.

*‡Lợi suất 3Y/1Y tính từ `close` chưa điều chỉnh đầy đủ cổ tức bằng cổ phiếu (xem lưu ý mục 2.4); xu hướng tương đối vs VNINDEX là chiều hướng, không phải con số tuyệt đối.*

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-21`)

*Dữ liệu đã sử dụng chuỗi giá điều chỉnh (`adj_close` / OHLC adjusted) từ `market_prices_daily` trên Supabase.*

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | **19,809** | **19,936** | **21,084** | 19,860–20,523 (42.30%); 20,982–21,237 (15.47%) | 21,492–21,900 (3.11%); 19,350–19,707 (3.60%) | Giá `19,350` rơi **dưới `VAL 60D`**, vào vùng `LVN` mỏng `19,350–19,707`; cản dày ở `19.9–21.2k` |
| **120D** | **19,866** | **21,113** | **21,844** | 20,296–21,500 (49.25%); 19,866–20,210 (11.12%); 22,016–22,274 (8.63%) | 22,446–23,650 (7.30%); 19,350–19,694 (1.54%) | Nằm **dưới `VAL 120D`**, vùng `19.4–19.7k` rất mỏng; kháng cự lõi 6 tháng tại `20.3–21.5k` (49.3% KL) |
| **250D** | **22,072** | **24,150** | **26,371** | 23,362–24,938 (48.61%); 21,069–21,213 (2.85%) | 25,655–26,514 (4.45%); 22,359–23,075 (3.33%); 19,350–19,780 (0.89%) | Giá cách rất xa `VAL 250D` (`22,072`); phía trên có cung kẹp 1 năm dày đặc `23.4–24.9k` |
| **500D** | **21,225** | **23,915** | **26,605** | 23,097–26,137 (57.35%); 19,822–20,290 (6.12%); 20,524–20,758 (3.01%) | 15,845–18,886 (2.85%); 26,371–27,541 (2.61%); 21,459–21,927 (1.95%) | Rời xa khối cân bằng 2 năm (`23.1–26.1k`); nếu thủng `19,350` rơi vào `LVN` rộng `15.8–18.9k` |

**Nhận xét Volume Profile:** Tại giá snapshot **`19,350 VND`**, HPG đang giao dịch **dưới `VAL` của cả 4 khung** (`60D: 19,809`, `120D: 19,866`, `250D: 22,072`, `500D: 21,225`) và đứng ngay đáy vùng **`LVN` mỏng `19,350–19,707`**. Nếu đóng cửa thủng `19,350`, bản đồ 500D mở ra **`LVN` rộng `15,845–18,886` (chỉ 2.85% KL)** tiềm ẩn rủi ro trượt giá mạnh. Chiều hồi phục cần vượt và hấp thụ **`HVN` `19,860–20,523` (42.3% KL 60D)** rồi mới hướng tới `POC 120D` (`21,113`).

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-08` → `2026-12-21`)

| Ngày | Mở–Cao–Thấp–Đóng | KL (triệu CP) | GTGD (tỷ) | Ngoại ròng (tỷ) |
| :--- | :---: | ---: | ---: | ---: |
| `2026-12-08` | 20,000–20,150–19,700–**19,700** | 23.48 | 342.87 | -21.37 |
| `2026-12-09` | 19,700–20,000–**19,350**–**20,000** | **29.55** | 497.99 | +4.21 |
| `2026-12-10` | 19,950–20,250–19,800–**20,200** | 13.62 | 268.48 | **+53.65** |
| `2026-12-11` | 20,000–20,150–19,800–**19,800** | 14.30 | 280.89 | -0.34 |
| `2026-12-14` | 19,950–20,100–19,800–**19,800** | 11.39 | 221.94 | **+47.39** |
| `2026-12-15` | 19,800–20,150–19,750–**20,050** | 16.23 | 318.31 | **+73.52** |
| `2026-12-16` | 20,000–20,100–19,900–**19,900** | 12.34 | 233.93 | -19.27 |
| `2026-12-17` | 19,900–20,000–19,900–**19,900** | 11.64 | 224.23 | -13.17 |
| `2026-12-18` | 20,000–20,050–19,800–**19,800** | 13.94 | 277.42 | **+76.22** |
| `2026-12-21` | 19,800–19,950–19,350–**19,350** | 20.26 | 369.99 | +6.80 |

*GTGD lấy từ `total_match_value` (÷ `1e9`), ngoại ròng lấy từ `foreign_net_value_total` (÷ `1e9`) trên `market_prices_daily` (10/10 phiên đủ dữ liệu).*

- **Dòng tiền khối ngoại 10 phiên:** Tổng mua ròng **`+207.64 tỷ VND`** (6/10 phiên mua ròng), dẫn dắt bởi 4 phiên gom mạnh `12-18` (`+76.22 tỷ`), `12-15` (`+73.52 tỷ`), `12-10` (`+53.65 tỷ`) và `12-14` (`+47.39 tỷ`). Đáng chú ý, ngay trong phiên giảm mạnh `12-21`, khối ngoại **vẫn mua ròng `+6.80 tỷ`** — cho thấy có lực hấp thụ cung chủ động từ tổ chức tại vùng đáy 52 tuần.
- **Kết luận VSA tại `2026-12-21`:** Phiên **`2026-12-21` đóng cửa đúng đáy `19,350 VND`** với GTGD tăng lên **`369.99 tỷ`** — kiểm định trực tiếp đáy `Spring 12-09` và đáy 52W (`RSI(14) = 32.73`). Dù ngoại kiên trì gom, lực bán nội vẫn đè nặng khiến giá chưa thoát được áp lực; cần theo dõi chặt phản ứng cầu giữ mốc `19,350` và xác nhận vượt **`20,500–21,100`** (`HVN 60D` + `POC 120D`) với GTGD ≥ `450–500 tỷ/phiên` để xác nhận đảo chiều.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`19,350 – 20,000`** (đáy 52W, đáy Spring `12-09`, POC 60D).
- **Vùng kháng cự ngắn / Điểm kích hoạt Breakout:** **`20,600 – 21,300`** (`MA50` 20,582 + `MA100` 20,970 + POC 120D 21,090–21,308). Vượt `21,300` kèm KL ≥ 25M CP mở đường lên `MA200` ≈ **`23,200`**.
- **Mục tiêu trung hạn (Target):** **`23,200`** (`MA200`) → **`26,500 – 27,100`** (`POC 250D`, vùng cung kẹp hàng cũ — cần điều chỉnh theo chia cổ phiếu khi đánh giá).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng **`19,350`** kèm khối lượng lớn.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:**
   (i) **Tính chu kỳ** của giá thép/quặng/than cốc và cạnh tranh thép Trung Quốc có thể nén biên gộp (17.17% TTM) như giai đoạn 2022–2023 (10.9–11.9%);
   (ii) **Đòn bẩy tuyệt đối cao:** nợ vay 105,737 tỷ, lãi vay TTM 5,864 tỷ, `Net Debt / EBITDA 1.41x`, `current ratio 1.11` — nhạy với lãi suất;
   (iii) **Chất lượng Q1/2026:** LNST CĐ mẹ quý 1 (8,994 tỷ, biên ròng 17.0%) cao hơn mặt bằng Q2–Q3 → cần kiểm tra thành phần lợi nhuận bất thường;
   (iv) **Capex tiếp diễn** (`CIP` 16,113 tỷ, Capex Q2/2026 -7,034 tỷ) làm `FCF` theo quý biến động;
   (v) Kỹ thuật: xu hướng giảm trung hạn (dưới `MA200` -14.2%, tụt hậu VNINDEX 1Y -13.6pp) và vùng cung 26–28k phía trên;
   (vi) **Chân dung hành vi (Pure P&V):** Không có cảnh báo `Shift` (`NO`), độ nhạy giảm tốt hơn thị trường (`DEFENSIVE`, `Down Capture = 0.68`), thanh khoản thực tế rất sâu (`ADTV₂₀ = 306.2 tỷ/phiên`) → **rủi ro trượt giá thoát lệnh thấp**, phù hợp thực thi giải ngân/tái cân bằng theo quy mô rổ `CORE`.
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN ƯU TIÊN CAO TRONG `CORE` (10% sleeve Core)** — hội tụ **cơ bản bùng nổ** (LNST TTM +77.6%, `ROE 19.69%`, `FCF` dương) + **định giá rẻ** (`P/E ex-MI 5.95x`, `P/B ex-MI 1.10x`, `EV/EBITDA` 5.30–6.37x) + **khối ngoại mua ròng** (+5,054 tỷ/1 năm; +204.7 tỷ/20 phiên) + đang kiểm định đáy 52W `19,350`. Khuyến nghị **tích lũy/tái cân bằng theo tỷ trọng mục tiêu** trong vùng `19,350–20,200`, tăng tỷ trọng khi xác nhận breakout `>21,300` với thanh khoản.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/E (ex-MI) 5.95x`, `P/B (ex-MI) 1.10x`, `EV/EBITDA 5.30x` (giá `19,350`); vùng gom `19,350–20,200` | **Active (`CORE`)** | Đồng bộ chuẩn giá đóng cửa `2026-12-21`, `% MA`, `RSI(14)`, `ATR(14)` và VSA 10 phiên; `bsa210 = 772.9 tỷ` (0.52%); `FCF` TTM `+13,008 tỷ`; theo dõi Q4/2026: biên gộp ≥ 17%, `Net Debt/EBITDA` < 1.4x, nguồn lợi nhuận Q1/2026 |
