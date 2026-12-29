# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — REE

> **Mã cổ phiếu:** `REE` — Công ty Cổ phần Cơ Điện Lạnh (Refrigeration Electrical Engineering Corporation)
> **Phân loại doanh nghiệp:** `NON_FINANCIAL` (Phi tài chính — Năng lượng, Hạ tầng nước, M&E, Bất động sản văn phòng)
> **Nhóm danh mục neo-fund:** `CORE` (`CORE_DIAMOND10_HPG_EW`, tỷ trọng mục tiêu **10% sleeve Core / 4% toàn quỹ**)
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q1–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-21` (`market_prices_daily`, 1.483 phiên)
> **Ngày lập báo cáo:** `2026-12-21`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **43,850 VND** | `market_prices_daily` |
| Số CP lưu hành (Q3/2026) | **623.40 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-21` | **27,336.1 tỷ VND** | `43,850 × 623.40M` |
| Doanh thu thuần TTM / LNST CĐ mẹ TTM | **11,044.3 / 2,753.5 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`financial_fundamentals`) |
| `P/E` (ước tính tại `43,850`, **ex-MI**) / `P/B` (**ex-MI**) | **9.93x / 1.21x** | EPS TTM (loại trừ CĐTS `isa21`): **~4,417 VND**; BVPS Q3/2026 (loại trừ CĐTS `bsa210`): **~36,148 VND** |
| `EV/EBITDA` (Q3/2026 Vietcap / ước tính) | **8.61x / 6.63x** | `statistics.evToEbitda` (Q3/2026); tính lại bỏ lợi ích CĐTS (`EV = 27,336.1 + 3,504.6`) |
| Thanh khoản TB 20 phiên / 60 phiên | **28.92 / 26.27 tỷ VND/phiên** | `market_prices_daily.total_match_value` (đạt chuẩn ≥ 10–20 tỷ) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **13 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` |

**Luận điểm cốt lõi:**
REE là cổ phiếu phòng thủ–tăng trưởng có bảng cân đối rất lành mạnh (`D/E = 0.68x`, `Net Debt / EBITDA = 0.75x`, tiền & đầu tư ngắn hạn gần 8.000 tỷ VND). Giai đoạn 2025–2026 đánh dấu sự phục hồi doanh thu (vượt mốc 11.000 tỷ TTM) nhưng đồng thời doanh nghiệp **bước vào chu kỳ đầu tư mới (Capex mở rộng mạnh)** với XDCB dở dang (`CIP`) tăng vọt lên **4.857 tỷ VND** trong Q3/2026 (+234% so với cuối 2024). Cổ phiếu đang chiết khấu **-32.04%** (đã điều chỉnh) từ đỉnh 52 tuần về vùng định giá hợp lý (`P/B ex-MI ~ 1.21x`, `P/E ex-MI ~ 9.93x`), đang tạo nền tích lũy quanh **42.500–45.500 VND**.

---

## 2. Phân tích Cơ bản (Doanh nghiệp Phi tài chính)

### 2.1. Quy mô & Tăng trưởng (FY2021 – FY2025 & Q1–Q3/2026)

*Đơn vị: tỷ VND (trừ %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Doanh thu thuần (`isa3`) | 5,809.8 | 9,371.9 | 8,569.9 | 8,383.7 | 10,011.6 | 2,470.8 | 2,426.4 | 3,269.6 | **11,044.3** |
| Lợi nhuận gộp (`isa5`) | 2,310.0 | 4,329.8 | 3,709.9 | 3,124.1 | 3,775.2 | 1,046.2 | 918.5 | 1,088.0 | **4,092.3** |
| EBIT (`statistics.ebit`) | 1,854.5 | 3,663.3 | 2,954.3 | 2,428.3 | 3,000.5 | 3,075.0* | 3,120.1* | 3,198.4* | **3,198.4** |
| EBITDA (`statistics.ebitda`) | 2,747.2 | 4,888.5 | 4,218.2 | 3,726.8 | 4,385.4 | 4,477.1* | 4,556.1* | 4,649.3* | **4,649.3** |
| Chi phí lãi vay (`isa8`) | -663.2 | -882.7 | -938.9 | -738.0 | -687.7 | -172.4 | -198.1 | -192.2 | **-732.8** |
| LNST hợp nhất (`isa20`) | 2,135.4 | 3,515.4 | 2,786.7 | 2,396.0 | 3,150.4 | 938.7 | 781.3 | 926.0 | **3,415.6** |
| LNST CĐ mẹ (`isa22`) | 1,855.1 | 2,692.5 | 2,188.3 | 1,993.4 | 2,529.1 | 714.2 | 631.3 | 788.0 | **2,753.5** |

*\*Ghi chú kiểm chứng: Với các kỳ quý (`Q`), các trường `ebit`, `ebitda` trong `raw_json->'statistics'` của Vietcap là số **TTM (RATIO_TTM)**.*

**Nhận xét tăng trưởng:**
- **Phục hồi rõ nét sau đáy 2024:** Doanh thu FY2025 tăng **+19.4% YoY** (10,011.6 tỷ), LNST CĐ mẹ tăng **+26.9% YoY** (2,529.1 tỷ).
- **Đà tăng tốc tiếp diễn trong 9T/2026:**
  - Q1/2026: DT +19.5% YoY, LNST CĐ mẹ +16.8% YoY.
  - Q2/2026: DT -3.5% YoY, LNST CĐ mẹ +1.3% YoY.
  - Q3/2026: DT bứt phá **+28.1% YoY** (3,269.6 tỷ), LNST CĐ mẹ **+16.9% YoY** (788.0 tỷ).
  - TTM Q3/2026 đưa doanh thu lên kỷ lục mới (**11,044.3 tỷ**, +10.3% so với FY2025) và LNST CĐ mẹ đạt **2,753.5 tỷ** (vượt đỉnh FY2022 là 2,692.5 tỷ).

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vốn lưu động

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 39.76% | 46.20% | 43.29% | 37.26% | 37.71% | 37.17% | 38.12% | **37.05%** |
| Biên EBIT (`ebitMargin`) | 31.92% | 39.09% | 34.47% | 28.96% | 29.97% | 29.53% | 30.21% | **28.96%** |
| Biên ròng (`afterTaxProfitMargin`) | 36.76% | 37.51% | 32.52% | 28.58% | 31.47% | 31.42% | 32.10% | **30.93%** |
| `ROE` | 12.99% | 18.69% | 13.33% | 11.01% | 12.69% | 12.83% | 12.55% | **12.76%** |
| `ROA` | 7.09% | 8.19% | 6.36% | 5.59% | 6.62% | 6.74% | 6.59% | **6.62%** |
| `ROIC` | 6.55% | 11.97% | 9.37% | 7.39% | 8.42% | 8.61% | 8.70% | **8.45%** |
| `DSO` (ngày thu tiền) | 106.3 | 91.5 | 128.8 | 130.5 | 103.7 | 98.7 | 97.7 | **90.5** |
| `DIO` (ngày tồn kho) | 84.5 | 80.9 | 106.6 | 96.7 | 86.7 | 80.3 | 88.5 | **91.1** |
| `DPO` (ngày trả tiền) | 67.4 | 47.4 | 47.7 | 46.6 | 58.0 | 51.7 | 57.2 | **68.0** |
| Chu kỳ tiền mặt (`CCC = DSO + DIO - DPO`)* | 123.3 | 125.0 | 187.7 | 180.6 | 132.4 | 127.2 | 128.9 | **113.6** |

*\*Ghi chú kiểm chứng: Tính chuẩn theo `CCC = DSO + DIO - DPO` từ số `daySaleOutstanding`, `daysInventoryOutstanding`, `daysPayableOutstanding` trên Supabase (không dùng trường `statistics.cashCycle` của Vietcap vì giá trị nguồn đang bị cộng thêm ngày, ví dụ Q3/2026 là `297.5` ngày).*

**Nhận xét:**
- Biên lợi nhuận gộp ổn định ở vùng **37%–38%** (thấp hơn đỉnh thủy điện thuận lợi FY2022 là 46.2%, nhưng cao hơn nhiều mặt bằng doanh nghiệp xây lắp/công nghiệp thông thường nhờ tỷ trọng mảng năng lượng & cho thuê văn phòng).
- **ROE giữ ổn định 12.5%–12.8%**, **ROIC cải thiện lên 8.45%** (từ đáy 7.39% năm 2024).
- Chất lượng thu hồi công nợ cải thiện tích cực (`DSO` giảm từ 130.5 ngày năm 2024 về **90.5 ngày** Q3/2026).

### 2.3. Sức khỏe Tài chính, Dòng tiền & Chu kỳ Capex

*Đơn vị: tỷ VND (trừ hệ số)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản | 31,827.0 | 33,914.6 | 34,912.3 | 36,362.3 | 40,074.9 | **44,397.6** |
| Vốn chủ sở hữu hợp nhất (`bsa78`) | 16,357.9 | 19,203.7 | 20,770.1 | 22,454.8 | 24,796.5 | **26,378.9** |
| Lợi ích CĐ không kiểm soát (`bsa210`) | 3,055.9 | 3,697.4 | 3,452.0 | 3,554.7 | 3,850.4 | **3,844.4** |
| **VCSH cổ đông công ty mẹ (`bsa78 - bsa210`)** | 13,302.0 | 15,506.3 | 17,318.1 | 18,900.1 | 20,946.1 | **22,534.5** |
| Tiền + Đầu tư ngắn hạn (`bsa2+bsa5`) | 2,744.4 | 2,900.6 | 4,155.2 | 6,696.0 | 7,748.4 | **7,960.6** |
| Tổng nợ vay (`bsa56+bsa71`) | 11,974.0 | 11,401.1 | 10,742.8 | 10,397.0 | 10,852.3 | **11,465.2** |
| **Nợ vay ròng (Net Debt)** | 9,229.6 | 8,500.5 | 6,587.6 | 3,701.0 | 3,103.9 | **3,504.6** |
| `Net Debt / EBITDA` | 3.36x | 1.74x | 1.56x | 0.99x | 0.71x | **0.75x** |
| XDCB dở dang (`CIP`, `bsa188`) | 406.0 | 549.1 | 1,607.8 | 1,452.6 | 2,433.2 | **4,857.4** |
| `D/E` (tổng nợ phải trả/VCSH) | 0.95x | 0.77x | 0.68x | 0.62x | 0.62x | **0.68x** |
| `Vay có lãi / VCSH` (`debtPerEquity`) | 0.73x | 0.59x | 0.52x | 0.46x | 0.44x | **0.43x** |
| Thanh toán hiện hành / nhanh | 1.68 / 1.20 | 2.10 / 1.46 | 2.41 / 1.91 | 2.77 / 2.33 | 2.66 / 1.61 | **2.08 / 1.78** |
| `CFO` (`cfa18`) | 1,524.6 | 1,569.1 | 2,816.8 | 3,783.5 | 2,710.9 | **4,309.5 (TTM)** |
| `Capex` (`cfa19`) | -3,912.3 | -738.1 | -872.5 | -1,035.0 | -2,022.5 | **-3,907.9 (TTM)** |
| **Dòng tiền tự do (`FCF = CFO + Capex`)** | -2,387.7 | 831.0 | 1,944.3 | 2,748.5 | 688.4 | **+401.6 (TTM)** |
| Chi phí lãi vay (`isa8`) | -663.2 | -882.7 | -938.9 | -738.0 | -687.7 | **-732.8 (TTM)** |
| **Khả năng trả lãi (`ICR = EBIT / |Lãi vay|`)** | 2.80x | 4.15x | 3.15x | 3.29x | 4.36x | **4.36x** |

**Điểm nhấn quan trọng:**
1. **Dòng tiền kinh doanh rất mạnh:** `CFO / LNST CĐ mẹ` đạt **1.56x** (TTM), chứng minh chất lượng lợi nhuận tiền thật cao.
2. **Tín hiệu chu kỳ đầu tư mới (Capex cycle):** `CIP` nhảy vọt từ 1.453 tỷ (FY2024) → 2.433 tỷ (FY2025) → **4.857 tỷ VND (Q3/2026)**, kéo theo Capex TTM đạt **-3.908 tỷ** (gần tương đương năm 2021). Dù vậy, REE vẫn tự tài trợ được toàn bộ Capex nhờ `CFO`, giữ `FCF` dương (**+401.6 tỷ**) và `Net Debt / EBITDA` chỉ **0.75x**.
3. **Chính sách cổ tức đều đặn** (`corporate_events`): Hàng năm duy trì **1.000 VND tiền mặt/CP** + **15% cổ phiếu** (gần nhất: tiền mặt `2026-02-26`, cổ phiếu 15% `2026-05-18`, ESOP 0.08% `2026-08-19`).

### 2.4. Định giá (Loại trừ Lợi ích CĐ thiểu số — ex-MI) & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares` → `P/E (ex-MI) = Giá / EPS_TTM (ex-MI)` *(loại trừ `isa21` = 137.96 tỷ Q3/2026, 621.28 tỷ FY2025)*.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares` → `P/B (ex-MI) = Giá / BVPS (ex-MI)` *(loại trừ `bsa210` = **3,844.39 tỷ** Q3/2026, chiếm **14.57%** tổng VCSH)*.
- **So sánh lịch sử định giá (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (Q3/2026 Vietcap) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 11.95x | 7.52x | 12.71x | 14.41x | 9.55x | 11.23x | **10.09x** |
| `P/B` | 1.67x | 1.31x | 1.61x | 1.52x | 1.15x | 1.45x | **1.23x** |
| `EV/EBITDA` | 11.76x | 6.24x | 8.43x | 8.99x | 7.29x | 8.54x | **8.61x** |

  - Tại giá `43,850` (`2026-12-21`): `P/E (ex-MI)` = `43,850 / 4,417` ≈ **9.93x** (thấp hơn TB 5 năm 11.23x); `P/B (ex-MI)` = `43,850 / 36,148` ≈ **1.21x** (thấp hơn TB 5 năm 1.45x, cao hơn đáng kể so với mức gộp CĐTS `1.04x`); `EV/EBITDA` ước tính bỏ lợi ích CĐTS: **`6.63x`** (tham chiếu thận trọng Vietcap Q3/2026: `8.61x`).
- **Sự kiện doanh nghiệp (`corporate_events`, từ 2021):**

| Ngày GDKHQ | Loại | Nội dung |
| :--- | :--- | :--- |
| `2026-08-19` | Phát hành ESOP | **0.08%** cho CBCNV |
| `2026-05-18` | Cổ tức cổ phiếu | **15.0%** |
| `2026-02-26` | Cổ tức tiền mặt | Đợt 1/2025 — **1,000 VND/CP** |
| `2025-06-11` | Cổ tức cổ phiếu | **15.0%** |
| `2025-02-27` | Cổ tức tiền mặt | Đợt 1/2024 — **1,000 VND/CP** |
| `2024-05-21` | Cổ tức cổ phiếu | **15.0%** |
| `2024-04-12` | Cổ tức tiền mặt | Cả năm 2023 — **1,000 VND/CP** |
| `2023-05-19` | Cổ tức cổ phiếu | **15.0%** |
| `2023-02-28` | Cổ tức tiền mặt | Đợt 1/2022 — **1,000 VND/CP** |
| `2022-05-17` / `2022-04-19` | Cổ tức CP / tiền mặt | **15.0%** cổ phiếu + **1,000 VND/CP** (năm 2021) |

  *Lưu ý kỹ thuật:* Đợt chia CP 15% ngày `2026-05-18` tạo chênh lệch giữa vùng `VP 250D` trước chia (`60–64k`) và nền giá mới sau chia (`44–47k`).
- **Đồng thuận Quỹ (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **13 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **20.22 triệu CP** (~**907.8 tỷ VND**), tỷ trọng TB **5.11%** (cao nhất **6.23%**).
  - Danh sách tiêu biểu: `FUEVFVND`, `VINACAPITAL-VESAF`, `VINACAPITAL-VEOF`, `VINACAPITAL-VDEF`, `BVPF`, `LGVF`, `FUEKIVND`, `FUEMAVND`.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-21`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `REE` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-21`) | **43,850** | 1,618.66 | — |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | 44,662 / 45,704 / 45,966 / 49,196 | 1,659 / 1,700 / 1,740 / 1,768 | REE dưới cả 4 đường MA: `MA20` **-1.82%**, `MA50` **-4.06%**, `MA100` **-4.60%**, `MA200` **-10.87%** |
| Đỉnh / Đáy 52 tuần (đã ĐC) | 64,524 / 42,500 | 1,933 / 1,586 | Drawdown **-32.04%** từ đỉnh 52W, cách đáy 52W **+3.18%** (theo `adj_close`) |
| `RSI(14)` (SMA) | **49.14** | 59.37 | Trung tính (tính đến `2026-12-21`) |
| `ATR(14)` / Biến động 1 năm | **829 VND (1.89%)** / **23.67%** | 23 pts (1.41%) / 19.61% | Biên độ biến động thấp, đặc trưng cổ phiếu phòng thủ |
| Lợi suất `1W` / `1M` / `3M` | **+1.92% / -7.11% / -0.44%** | -0.86% / -4.57% / -9.06% | **Vượt trội mạnh trong 3M (+8.62% vs VNINDEX)** và 1W (+2.78%) |
| Lợi suất `6M` / `YTD` / `1Y` / `3Y` | -14.36% / -16.00% / -18.15% / +20.98% | -12.88% / -9.29% / -3.60% / +45.28% | Tụt hậu trung-dài hạn do áp lực điều chỉnh 1H/2026 |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` | **+3.96 / +0.77 / +16.04 tỷ** | -14,462 / -44,341 / -135,231 tỷ | **Tích cực nổi bật**: khối ngoại mua ròng nhẹ ở cả 3 khung (`20/20`, `60/60`, `250/250` phiên đủ dữ liệu) |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-21`)

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 44,716 | **47,668** | 48,604 | 44,716–46,156 (29.53%); 47,452–48,172 (16.80%); 43,996–44,140 (2.65%) | **42,700–43,708 (3.30%)**; 48,604–48,748 (0.84%); 49,756–49,900 (0.98%) | Giá `43,850` dưới `VAL` 60D; kháng cự ngắn `44.7–46.2k` (~29.5% KL) và `47.5–48.2k` |
| **120D** | 44,712 | **45,423** | 48,346 | 44,870–46,450 (33.75%); 46,924–48,188 (25.35%) | **42,500–43,764 (2.66%)**; 48,504–48,820 (1.72%); 49,294–49,610 (1.82%) | 59.1% KL 6 tháng tập trung ở `44.9–48.2k` (`POC 120D` `45,423` sát `MA50` `45,704`) |
| **250D (1Y)** | 47,786 | **53,292** | 62,762 | 52,191–53,953 (21.10%); 44,702–46,464 (13.47%); 46,905–48,226 (9.73%) | **42,500–43,821 (1.09%)**; 61,441–64,524 (3.89%); 58,798–59,679 (1.89%) | Giá dưới hẳn `VAL 250D`; cung kẹp lớn 1 năm ở `52.2–54.0k` (sau điều chỉnh chia CP 15%) |
| **500D (2Y)** | 49,543 | **53,288** | 59,677 | 55,271–58,796 (31.22%); 52,187–54,830 (23.53%); 49,543–49,983 (2.87%) | **42,493–44,696 (2.58%)**; 60,118–64,524 (3.57%) | Toàn bộ `VAL–VAH` 2 năm (`49.5–59.7k`) nằm trên giá hiện tại; giá đang đứng trong `LVN` đáy `42.5–44.7k` |

**Nhận xét cấu trúc cung–cầu tại `2026-12-21`:** Giá đóng cửa **`43,850`** nằm **dưới `VAL` của cả 4 khung (`60D: 44,716`, `120D: 44,712`, `250D: 47,786`, `500D: 49,543`)**. Phía dưới ngay sát giá là **vùng `LVN` mỏng `42,500–43,821` (chỉ 1.1–3.3% KL)** → cần đặc biệt canh mốc hỗ trợ cứng `42,500` (đáy 52W) vì mất mốc này không còn đệm khối lượng gần. Phía trên, cụm **`HVN` lõi `44,700–48,200`** (hội tụ `POC 120D` `45,423` và `POC 60D` `47,668`) là kháng cự đầu tiên cần hấp thụ để quay lại Value Area.

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-08` → `2026-12-21`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (nghìn CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-08` | 44,200 | 44,450 | 43,300 | 43,300 | 638.5 | 27.87 | 0.00 |
| `2026-12-09` | 43,300 | 44,250 | 42,700 | 44,250 | 615.3 | 26.78 | 0.00 |
| `2026-12-10` | 44,250 | 44,650 | 44,000 | 44,250 | 292.3 | 12.07 | -0.10 |
| `2026-12-11` | 44,000 | 44,150 | 43,850 | 43,850 | 254.8 | 11.20 | +0.12 |
| `2026-12-14` | 44,250 | 44,850 | 43,900 | 44,550 | 396.1 | 17.59 | -0.45 |
| `2026-12-15` | 44,700 | 44,950 | 44,400 | 44,600 | 280.3 | 12.56 | +0.10 |
| `2026-12-16` | 44,600 | 45,550 | 44,400 | 45,100 | 332.5 | 15.02 | 0.00 |
| `2026-12-17` | 45,100 | 45,750 | 45,000 | 45,350 | 296.9 | 13.47 | -0.13 |
| `2026-12-18` | 45,300 | 45,450 | 44,600 | 44,600 | 293.3 | 13.20 | +0.18 |
| `2026-12-21` | 44,600 | 44,600 | 43,750 | **43,850** | 365.6 | 16.12 | +0.26 |

- **Dòng tiền khối ngoại 10 phiên:** Tổng khối ngoại **gần như cân bằng tuyệt đối (`-0.01 tỷ VND`, đủ `10/10` phiên)**. Đáng chú ý trong 2 phiên giảm `12-18` và `12-21`, khối ngoại **đều mua ròng nhẹ (`+0.18` và `+0.26 tỷ`)**, còn phiên xả lớn nhất chỉ **`-0.45 tỷ` (`12-14`)** → áp lực bán chủ động từ khối ngoại bằng không (tiếp nối xu hướng mua ròng `+3.96 tỷ` trong 20D).
- **Thử lại `MA50` không thành công (`12-17` → `12-21`):** Sau khi hồi lên `45,350` (`12-17`, chạm `45,750` sát `POC 120D`/`MA50`), REE điều chỉnh 2 phiên về **`43,850 VND`** (`12-21`) với khối lượng thấp (`293.3k–365.6k CP`, GT khớp `13.20–16.12 tỷ`). Cấu trúc đáy `42,500–43,750` chưa bị xuyên thủng và cung bán tháo không xuất hiện.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Gom (Core Accumulation):** **`42,500 – 45,000`** (đáy 52W `42,500`, vùng HVN 44–45k).
- **Vùng kháng cự ngắn / Điểm kích hoạt Breakout:** **`45,800 – 47,400`** (`MA50`/`MA100` + `POC 60D`). Vượt `47,500` với thanh khoản ≥ `800k CP/phiên` mở ra nhịp hồi lên `50,000 – 51,500` (`MA200`).
- **Mục tiêu trung hạn (Target):** **`50,000 – 51,500`** (ngắn-trung hạn) và **`60,000 – 63,000`** (vùng `POC 250D` nếu chu kỳ mới xác nhận).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng **`42,500`** kèm khối lượng lớn.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:** (i) Rủi ro tiến độ và hiệu suất sinh lời của các dự án mới (`CIP` tăng mạnh lên 4.857 tỷ); (ii) Biến động thủy văn ảnh hưởng biên lợi nhuận mảng thủy điện; (iii) Áp lực kẹp hàng vùng `60,000–63,000` (chiếm >31% KL năm).
2. **Đề xuất vị thế (`CORE`):** **ĐẠT CHUẨN GIỮ TRONG `WATCHLIST` & RỔ CORE (`10%` sleeve Core)**. Định giá `P/B (ex-MI) ~ 1.21x` cùng dòng tiền `CFO` mạnh và tín hiệu `Spring` + `No Supply` ở vùng đáy 42.5–45k phù hợp để **tích lũy/tái cân bằng theo tỷ trọng mục tiêu**.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-21` | `P/B (ex-MI) ~ 1.21x`, `P/E (ex-MI) ~ 9.93x`, `EV/EBITDA ~ 6.63x` (giá `43,850`) | **Active (`CORE`)** | Đồng bộ chuẩn giá đóng cửa `2026-12-21`, `% MA`, `RSI(14)`, `ATR(14)` và VSA 10 phiên; loại trừ CĐTS (`bsa210 = 3,844.4 tỷ`, `isa21`); chờ Q4/2026 |
