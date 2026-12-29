# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — VCI

> **Mã cổ phiếu:** `VCI` — Công ty Cổ phần Chứng khoán Vietcap (Vietcap Securities JSC)
> **Phân loại doanh nghiệp:** `FINANCIAL — SECURITIES` (Doanh nghiệp Tài chính / Công ty Chứng khoán)
> **Nhóm danh mục neo-fund:** `SATELLITE` (Watchlist — `public.watchlist.group_type = 'SATELLITE'`, `is_active = true`, `market_tickers.is_watchlist = true`)
> **Lưu ý quy chế:** Thuộc sleeve `SATELLITE` / `WATCHLIST`, **chịu** quy tắc quản trị rủi ro và giới hạn tỷ trọng theo chế độ thị trường (`market_regime_weekly`) của `neo-fund`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q4/2025–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-28` (`market_prices_daily`)
> **Ngày lập / nâng cấp báo cáo:** `2026-12-29`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **14,850 VND** | `market_prices_daily` (**sát đáy 52W `14,700`**) |
| Số CP lưu hành (Q3/2026) | **1,152.23 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-28` | **17,110.6 tỷ VND** | `14,850 × 1,152.23M` |
| Doanh thu TTM / LNST CĐ mẹ TTM | **5,413.3 / 1,401.6 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isa3`, `isa22`) |
| `P/E` (**ex-MI**) / `P/B` (**ex-MI**) | **12.21x / 1.01x** | EPS TTM **1,216 VND**; BVPS **14,709 VND** (`bsa210 = 0`, `isa21 = 0`) |
| `ROE` / `ROA` / `ROIC` (Q3/2026 TTM) | **8.08% / 3.66% / 7.77%** | `statistics.roe`, `roa`, `roic` |
| Dư nợ Margin / VCSH (`bss215 / bsa78`) | **17,307.7 tỷ (102.1%)** | Trần pháp lý 200% — còn dư địa mở rộng **~16.6 nghìn tỷ** |
| Tài sản `FVTPL` / Tổng tài sản (`bsa6 / bsa53`) | **4,237.3 tỷ (10.5%)** | Tương đương **25.0% VCSH** *(sạch nhất nhóm CK lớn)* |
| Tỷ suất cổ tức tiền mặt FY2025 (tại `14,850`) | **5.05%/năm** (`750 VND/CP`) | `corporate_events` (kèm **CP thưởng 35%** `2026-03-26`) |
| Thanh khoản TB 20 phiên | **130.44 tỷ VND/phiên** | `market_prices_daily` (thanh khoản cao) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **5 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` (**4.53M CP**, ~84.3 tỷ) |

**Luận điểm cốt lõi:**
VCI là công ty chứng khoán có **cơ cấu tài sản sạch và ít rủi ro tự doanh `FVTPL` nhất** trong nhóm 3 mã chứng khoán Watchlist (`FVTPL / VCSH` chỉ **`25.0%`**, so với `SSI` `112.6%` và `VND` `103.9%`). Chiến lược chuyển dịch của VCI sang **cho vay Margin (`1,726.2 tỷ TTM`, tăng 4 quý liên tiếp)** đang bù đắp tốt cho tính chu kỳ của mảng môi giới (`1,009.6 tỷ TTM`). Sau chuỗi tăng vốn rất mạnh giai đoạn 2024–2026 (riêng lẻ `25%` & `17.6%`, thưởng CP `30%` & `35%`, đẩy VCSH lên **`16,948.1 tỷ`** — gấp **`2.59x`** năm 2021) và nhịp giảm **`-41.96% YTD`** (`-52.4%` từ đỉnh 52W `31,181`), cổ phiếu đã chiết khấu về **`P/B ex-MI = 1.01x`** (chiết khấu **`-42%`** so với TB 5Y `1.75x`). Tuy nhiên, chỉ báo **`RSI(14) = 20.69` cực kỳ quá bán** và lực bán tháo nội địa chưa có tín hiệu cạn cung — **ưu tiên quan sát tạo đáy thay vì bắt dao rơi**.

---

## 2. Phân tích Cơ bản (Đặc thù Công ty Chứng khoán)

### 2.1. Quy mô Thu nhập, Cơ cấu Doanh thu & Tăng trưởng (FY2021 – FY2025 & Q4/2025–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Tổng doanh thu HĐ (`isa3`)** | 3,707.1 | 3,156.2 | 2,472.5 | 3,695.5 | 4,980.2 | 1,526.3 | 1,406.5 | 1,175.8 | 1,304.7 | **5,413.3** |
| Lãi từ tài sản `FVTPL` (`iss115`) | 1,864.5 | 1,201.7 | 943.1 | 1,778.6 | 2,356.3 | 750.2 | 504.0 | 237.8 | 294.2 | **1,786.2** |
| Lỗ từ tài sản `FVTPL` (`iss124`) | -650.3 | -900.4 | -496.4 | -991.7 | -1,536.3 | -379.1 | -442.5 | -309.1 | -144.4 | **-1,275.1** |
| *Lãi ròng `FVTPL` (gộp)* | *1,214.2* | *301.3* | *446.7* | *786.9* | *820.0* | *371.1* | *61.5* | *-71.3* | *149.8* | ***511.1*** |
| **Lãi cho vay & phải thu (`iss120`)** | 576.9 | 708.2 | 689.0 | 872.9 | 1,204.8 | 376.3 | 414.5 | 463.0 | 472.4 | **1,726.2** |
| Doanh thu môi giới (`iss42`) | 857.3 | 1,011.2 | 535.4 | 729.6 | 1,000.2 | 257.1 | 339.9 | 225.7 | 186.9 | **1,009.6** |
| Chi phí hoạt động (`isa4`) | -1,326.1 | -1,398.5 | -1,063.6 | -1,717.4 | -2,391.0 | -619.4 | -631.8 | -515.6 | -402.8 | **-2,169.6** |
| **Lợi nhuận gộp (`isa5`)** | 2,380.9 | 1,757.7 | 1,408.9 | 1,978.1 | 2,589.2 | 906.9 | 774.6 | 660.3 | 901.8 | **3,243.6** |
| Chi phí tài chính (`iss146`) | -367.8 | -700.5 | -740.2 | -797.5 | -853.7 | -313.9 | -346.1 | -360.0 | -451.8 | **-1,471.8** |
| LNTT (`isa16`) | 1,850.6 | 1,059.7 | 570.1 | 1,089.3 | 1,629.2 | 543.7 | 403.9 | 270.8 | 426.8 | **1,645.2** |
| Lợi ích CĐTS (`isa21`) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | **0.0** |
| **LNST CĐ mẹ (`isa22`)** | 1,498.7 | 869.0 | 491.9 | 910.7 | 1,342.0 | 442.9 | 340.7 | 250.6 | 367.4 | **1,401.6** |

**Nhận xét tăng trưởng & chất lượng doanh thu:**
- **Phục hồi lợi nhuận bền bỉ sau đáy chu kỳ 2023:** Từ đáy **`491.9 tỷ` (FY2023)**, `LNST CĐ mẹ` tăng vọt **`+85.1% YoY` (FY2024: `910.7 tỷ`)**, **`+47.4% YoY` (FY2025: `1,342.0 tỷ`)**, và tiếp tục nhích lên **`1,401.6 tỷ` TTM Q3/2026** (dù vẫn thấp nhẹ `-6.5%` so với đỉnh chu kỳ FY2021 `1,498.7 tỷ`).
- **Tách bạch 3 trụ cột doanh thu trong 9T/2026 (Lũy kế LNST `958.7 tỷ` = 71.4% FY2025):**
  1. **Lãi cho vay margin (`iss120`) là "ngôi sao" tăng trưởng:** Tăng liên tục qua 4 quý (**`376.3` → `414.5` → `463.0` → `472.4 tỷ`**), đạt **`1,726.2 tỷ TTM` (31.9% doanh thu)** — cao gấp **`3.0x`** năm 2021. Đây là nguồn thu có tính dự báo cao nhất của VCI.
  2. **Môi giới (`iss42`) chịu áp lực thanh khoản thị trường:** Sau đỉnh ngắn hạn Q1/2026 (`339.9 tỷ`), doanh thu môi giới co lại **`-45.0%`** về **`186.9 tỷ` ở Q3/2026** (`1,009.6 tỷ TTM`, chiếm 18.7% doanh thu).
  3. **Tự doanh `FVTPL` biến động nhưng đã cân bằng lại ở Q3:** Sau khi lỗ ròng nhẹ `-71.3 tỷ` ở Q2/2026, danh mục `FVTPL` đã quay lại lãi ròng **`+149.8 tỷ` ở Q3/2026** (chỉ lỗ `-144.4 tỷ`, mức thấp nhất 4 quý gần nhất), kéo `LN gộp` Q3 bật tăng **`+36.6% QoQ`** lên **`901.8 tỷ`**.
- **Áp lực chi phí tài chính (`iss146`) cần giám sát:** Tăng liên tục từ **`-313.9 tỷ` (Q4/2025) → `-346.1` (Q1) → `-360.0` (Q2) → `-451.8 tỷ` (Q3/2026, `+43.9%` sau 3 quý)** do quy mô nợ vay ngắn hạn mở rộng mạnh để tài trợ dư nợ margin.

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vòng quay Vốn

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 64.23% | 55.69% | 56.98% | 53.53% | 51.99% | 51.99% | 51.06% | 55.83% | **59.92%** |
| Biên EBIT (`ebitMargin`) | 59.16% | 53.26% | 52.03% | 49.61% | 49.08% | 49.08% | 48.02% | 52.75% | **56.89%** |
| Biên ròng (`afterTaxProfitMargin`) | 40.43% | 27.53% | 19.90% | 24.64% | 26.95% | 26.95% | 25.07% | 26.20% | **25.89%** |
| **`ROE`** | 27.09% | 13.33% | 7.09% | 8.97% | 8.67% | 8.67% | 9.19% | 8.93% | **8.08%** |
| **`ROA`** | 11.98% | 5.63% | 3.12% | 4.15% | 4.29% | 4.29% | 4.45% | 4.08% | **3.66%** |
| **`ROIC`** | 16.99% | 13.11% | 7.87% | 7.18% | 7.17% | 7.17% | 7.48% | 7.54% | **7.77%** |

**Điểm nhấn phân tích:**
- **Biên lợi nhuận gộp hồi phục mạnh mẽ trong 2 quý gần nhất:** Từ đáy `51.06%` (Q1/2026) lên `55.83%` (Q2) và **`59.92%` (Q3/2026, `+886 bps`)**, tiến sát vùng đỉnh FY2021 (`64.23%`) nhờ thu hẹp lỗ tự doanh và mở rộng mảng margin có biên cao.
- **`ROE` thấp (`8.08%`) do "hiệu ứng mẫu số" tăng vốn ồ ạt:** Giai đoạn 2024–2025, VCI thực hiện 2 đợt phát hành riêng lẻ lớn (`25.0%` và `17.6%`), khiến **VCSH tăng vọt từ `7,371.2 tỷ` (FY2023) lên `18,009.9 tỷ` (FY2025, `+144%` trong 2 năm)**. Điều này tạm thời nén `ROE` xuống vùng một chữ số, song **`ROIC` tiếp tục cải thiện 4 quý liên tiếp (`7.17% → 7.48% → 7.54% → 7.77%`)**, chứng tỏ hiệu quả khai thác vốn lõi vẫn đang đi lên.

### 2.3. Chất lượng Tài sản, Cơ cấu Nguồn vốn & Đòn bẩy Tài chính

*Đơn vị: tỷ VND (trừ hệ số / %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 16,636.3 | 14,242.8 | 17,255.1 | 26,592.1 | 36,005.9 | 37,097.4 | 39,727.4 | **40,401.4** |
| Tiền & tương đương tiền (`bsa2`) | 1,131.7 | 3,423.5 | 787.9 | 4,743.8 | 3,213.7 | 2,048.2 | 3,648.9 | **3,009.5** |
| **Tài sản `FVTPL` (`bsa6`)** | 1,221.5 | 665.3 | 122.1 | 846.3 | 2,237.9 | 2,551.2 | 2,463.1 | **4,237.3** |
| **Các khoản cho vay / Margin (`bss215`)** | 7,701.2 | 5,279.3 | 7,992.5 | 11,221.7 | 16,167.2 | 16,613.4 | 17,145.8 | **17,307.7** |
| Tổng vay nợ ngắn hạn (`bsa56`) | 6,362.7 | 6,326.2 | 8,979.3 | 12,573.9 | 16,064.5 | 18,243.5 | 21,703.6 | **22,709.4** |
| VCSH hợp nhất (`bsa78`, `MI = 0`) | 6,541.9 | 6,495.5 | 7,371.2 | 12,944.3 | 18,009.9 | 17,319.4 | 17,137.9 | **16,948.1** |
| **`Margin / VCSH` (Trần pháp lý: 200%)** | 117.7% | 81.3% | 108.4% | 86.7% | 89.8% | 95.9% | 100.0% | **102.1%** |
| **`FVTPL / VCSH`** | 18.7% | 10.2% | 1.7% | 6.5% | 12.4% | 14.7% | 14.4% | **25.0%** |
| `FVTPL / Tổng tài sản` | 7.3% | 4.7% | 0.7% | 3.2% | 6.2% | 6.9% | 6.2% | **10.5%** |
| `Tổng nợ phải trả / VCSH` (`debtToEquity`) | 1.54x | 1.19x | 1.34x | 1.05x | 1.00x | 1.14x | 1.32x | **1.38x** |
| **`Vay có lãi / VCSH` (`debtPerEquity`)** | 0.97x | 0.97x | 1.22x | 0.97x | 0.89x | 1.05x | 1.27x | **1.34x** |
| Thanh toán hiện hành (`currentRatio`) | 1.72x | 1.89x | 1.81x | 2.03x | 2.07x | 1.86x | 1.73x | **1.71x** |

**Đánh giá chất lượng tài sản & độ an toàn:**
1. **Cơ cấu tài sản "sạch" nhất nhóm 3 công ty chứng khoán lớn:** Khác biệt hoàn toàn với `SSI` (`FVTPL = 47.2%` tổng TS) và `VND` (`FVTPL = 49.5%` tổng TS), **`FVTPL` của VCI chỉ chiếm `10.5%` tổng tài sản (`4,237.3 tỷ`, bằng `25.0%` VCSH)** — giúp VCI hạn chế tối đa rủi ro tín dụng trái phiếu doanh nghiệp hay biến động lãi suất. *(Lưu ý: `FVTPL` tăng `+72.0% QoQ` từ `2,463.1` lên `4,237.3 tỷ` ở Q3/2026 — cần tiếp tục theo dõi ở Q4/2026).*
2. **Dư địa cho vay Margin dồi dào (`102.1%` VCSH vs trần 200%):** Dư nợ margin tăng đều đặn **gấp `3.28x` so với đáy FY2022** (`5,279.3 → 17,307.7 tỷ`), nhưng vẫn còn dư địa pháp lý mở rộng thêm **~16,589 tỷ VND**.
3. **Điểm cần giám sát (Watch-item):** Nợ vay ngắn hạn tăng rất nhanh **`+41.4%`** từ cuối 2025 (`16,064.5 → 22,709.4 tỷ`), kéo tỷ lệ **`Vay có lãi / VCSH` từ `0.89x` lên `1.34x`** và `Current Ratio` giảm từ `2.07x` về **`1.71x`** (dù vẫn ở mức rất an toàn). Tiền mặt duy trì dồi dào **`3,009.5 tỷ`**.

### 2.4. Định giá (`ex-MI`), Chính sách Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (`bsa210 = 0`, `isa21 = 0`):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = 1,401.6 tỷ / 1,152.23M = 1,216 VND` → **`P/E (ex-MI) = 14,850 / 1,216 = 12.21x`**.
  - `BVPS (ex-MI) = 16,948.1 tỷ / 1,152.23M = 14,709 VND` → **`P/B (ex-MI) = 14,850 / 14,709 = 1.01x`**.
- **Định giá lịch sử 5 năm (Vietcap `statistics`, FY2021–FY2025):**

| Chỉ số | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TB 5 năm | Hiện tại (`2026-12-28`, ex-MI) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P/E` | 5.17x | 21.42x | 29.53x | 27.83x | 10.45x | **18.88x** | **12.21x** *(chiết khấu `-35.3%`)* |
| `P/B` | 1.18x | 2.87x | 1.97x | 1.96x | 0.78x | **1.75x** | **1.01x** *(chiết khấu `-42.3%`)* |

  - *Nhận xét:* Tại `14,850 VND`, **`P/B = 1.01x`** nằm sát ngưỡng giá trị sổ sách và **rẻ hơn TB 5 năm tới `42.3%`**; chỉ cao hơn đáy lịch sử FY2025 (`0.78x`). Trong nhóm 3 mã CK Watchlist, VCI có `P/B` thấp hơn `SSI` (`1.24x`) và cao hơn `VND` (`0.79x`).
- **Chính sách cổ tức & lịch sử tăng vốn (`corporate_events`, 2021–2026):**

| Ngày GDKHQ (`ex_date`) | Loại sự kiện | Chi tiết |
| :---: | :--- | :--- |
| `2026-06-26` | ESOP | Phát hành cho CBCNV tỷ lệ **0.4%** |
| `2026-03-26` | **CP thưởng + Tiền mặt** | **35.0% CP thưởng** + **250 VND/CP** (đợt 2/2025) |
| `2026-01-08` | Cổ tức tiền mặt | **500 VND/CP** (đợt 1/2025) |
| `2025-12-16` | **Phát hành riêng lẻ** | Tỷ lệ **17.6%** |
| `2025-07-02` | ESOP | Tỷ lệ **0.6%** |
| `2025-02-06` | Cổ tức tiền mặt | **250 VND/CP** (đợt 2/2024) |
| `2024-11-11` | **Phát hành riêng lẻ** | Tỷ lệ **25.0%** |
| `2024-09-12` | **CP thưởng** | Tỷ lệ **30.0%** |
| `2024-08-15` | Cổ tức tiền mặt | **400 VND/CP** (đợt 1/2024) |
| `2023-05-15` / `2022-12-27` | Cổ tức tiền mặt | `500 VND` / `700 VND` (năm 2022) |
| `2022-08-17` | Cổ tức cổ phiếu | **30.0%** |
| `2021-06-18` | CP thưởng | **100.0%** |

  - **Đánh giá cổ tức & pha loãng:** Tổng cổ tức tiền mặt FY2025 đạt **`750 VND/CP`** (**tỷ suất `5.05%/năm`** tại thị giá `14,850`). Tuy nhiên, **số lượng CP lưu hành đã tăng gấp `3.46x` trong 5 năm** (từ `333.00M` FY2021 lên `1,152.23M` Q3/2026), tạo ra áp lực cung pha loãng rất lớn mỗi khi các đợt phát hành riêng lẻ / CP thưởng về tài khoản.
- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **5 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **`4,533,862 CP`** (giá trị thị trường **`84.33 tỷ VND`**, tương đương `0.39%` vốn điều lệ), tỷ trọng TB rất cao **`9.74%`** (cao nhất **`15.09%`** tại `FUCTVGF4`):

| Quỹ tổ chức (`fund_code`) | Số CP nắm giữ | Giá trị thị trường (tỷ VND) | Tỷ trọng danh mục |
| :--- | ---: | ---: | :---: |
| `FUCTVGF4` | 1,480,000 | 27.53 | **15.09%** |
| `FUCTVGF5` | 1,120,000 | 20.83 | **13.74%** |
| `FUCTVGF3` | 1,310,000 | 24.37 | **12.69%** |
| `TCSME` | 242,000 | 4.50 | 4.48% |
| `FUEDCMID` | 381,862 | 7.10 | 2.70% |

  - *Nhận xét:* Dù số lượng quỹ nắm giữ còn khiêm tốn (5 quỹ vs 20 quỹ ở `SSI`), các quỹ nội có nắm giữ đều **đặt tỷ trọng rất cao (`12.7%–15.1%`)** ở nhóm quỹ đóng/chủ động (`FUCTVGF3/4/5`).

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `VCI` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **14,850** | 1,556.94 | **Sát đáy 52 tuần `14,700`** |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | **17,283 / 18,444 / 19,500 / 22,179** | 1,639 / 1,687 / 1,732 / 1,765 | Cách `MA20` **`-14.1%`**, `MA200` **`-33.0%`** (giảm cực dốc) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | **31,181 / 14,700** | 1,933 / 1,554 | Drawdown **`-52.38%`** từ đỉnh 52W |
| `RSI(14)` (SMA) | **20.69** | 22.06 | **Quá bán cực sâu** (thấp hơn cả VNINDEX) |
| `ATR(14)` | **646 VND (4.35%)** | 24 pts (1.51%) | **Biến động cao gấp `2.9x` VNINDEX** |
| Lợi suất `1W` / `1M` / `3M` | **-10.00% / -18.41% / -23.65%** | -3.81% / -5.86% / -12.42% | Kém hơn VNINDEX ở mọi khung ngắn hạn |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | **-39.01% / -41.96% / -40.27% / -34.78%** | -16.07% / -12.75% / -12.14% / +41.44% | **Underperform nặng (`-76.2%` vs VNINDEX trong 3Y)** |
| Thanh khoản TB 20 phiên | **130.44 tỷ VND/phiên** | — | Thanh khoản cao |
| Khối ngoại ròng `20D` / `60D` / `1Y` | **-38.07 / -417.87 / -516.96 tỷ** | — | Bán ròng chủ yếu ở 60D trước; **20D giảm tốc mạnh** |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 18,144 | **18,575** | 20,235 | `18,144–19,497` (53.70%); `19,989–20,235` (5.91%); `19,620–19,743` (2.97%) | `14,700–17,037` (12.24%); `20,358–20,850` (2.12%) | Kháng cự ngắn cực dày vùng `18.1k–19.5k` (>53% KL) |
| **120D** | 18,060 | **20,188** | 22,092 | `18,284–20,748` (52.31%); `21,420–22,540` (19.25%) | `14,700–17,388` (6.81%); `22,988–25,900` (5.06%); `17,836–18,060` (0.98%) | Cung kẹp 6 tháng siêu dày tại `18.3k–22.5k` (~71.6% KL) |
| **250D** | 20,304 | **26,072** | 29,533 | `24,589–27,555` (40.51%); `18,326–20,304` (20.59%) | `14,700–17,996` (4.77%); `28,874–31,181` (2.75%); `22,940–23,929` (2.09%) | Cản trung hạn `18.3k–20.3k`; tường cung 1Y `24.6k–27.6k` |
| **500D** | 19,351 | **26,751** | 29,076 | `24,425–28,654` (52.55%) | `14,700–18,083` (2.46%); `33,728–35,842` (2.73%); `21,043–21,465` (0.86%) | Cung dài hạn 2Y dày đặc ở `24.4k–28.7k` (>52% KL) |

**Nhận xét Volume Profile:** Tại giá đóng cửa snapshot **`14,850 VND`** (`2026-12-28`), VCI nằm **dưới sâu toàn bộ `VAL` của 4 khung (`60D: 18,144`, `120D: 18,060`, `250D: 20,304`, `500D: 19,351`)** và đang trượt trong **vùng `LVN` rất mỏng (`14,700–17,037` chỉ `12.24%` KL 60D; `14,700–17,996` chỉ `4.77%` KL 250D; `14,700–18,083` chỉ `2.46%` KL 500D)**. Khi không còn nền đỡ lịch sử phía dưới, biến động giá rất dễ mở rộng. Ở chiều hồi phục, vùng **`18,144–20,748`** (`HVN 60D/120D/250D`) là kháng cự lớn đầu tiên.

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 17,450 | 17,600 | 17,250 | 17,450 | 3.58 | 62.43 | -0.85 |
| `2026-12-16` | 17,450 | 17,800 | 17,350 | 17,650 | 4.46 | 75.12 | +2.66 |
| `2026-12-17` | 17,600 | 17,700 | 17,450 | 17,450 | 2.68 | 47.05 | -0.32 |
| `2026-12-18` | 17,550 | 17,550 | 17,100 | 17,100 | 6.17 | 106.91 | -5.50 |
| `2026-12-21` | 17,200 | 17,250 | 16,500 | 16,500 | 10.78 | 147.05 | -6.64 |
| `2026-12-22` | 16,500 | 17,200 | 15,900 | 16,500 | **13.44** | 212.75 | **-18.45** |
| `2026-12-23` | 16,400 | 16,850 | 16,350 | 16,350 | 5.56 | 92.02 | **+7.04** |
| `2026-12-24` | 16,200 | 16,500 | 15,450 | 15,600 | **12.59** | 183.58 | -0.41 |
| `2026-12-25` | 15,650 | 16,050 | 15,450 | 15,700 | 9.42 | 147.87 | -2.49 |
| `2026-12-28` | 15,700 | 15,800 | 14,700 | 14,850 | **13.27** | 201.04 | **+6.81** |

- **Đọc vị VSA & Cấu trúc cung–cầu:**
  1. **Tổng 10 phiên khối ngoại chỉ bán ròng nhẹ `-18.15 tỷ`:** Áp lực xả ngoại lớn nhất tập trung ở **`12-22` (`-18.45 tỷ`, `GTGD 212.75 tỷ`)**, đi kèm 2 phiên gãy nền **`12-18` (`-5.50 tỷ`)** và **`12-21` (`-6.64 tỷ`)**. Ở chiều ngược lại, khối ngoại mua ròng đỡ nhẹ tại `12-23` (`+7.04 tỷ`) và `12-28` (`+6.81 tỷ`).
  2. **Lực bán tháo chủ yếu đến từ khối nội:** Các phiên `12-22` (`13.44M CP`), `12-24` (`12.59M CP`) và `12-28` (`13.27M CP`) đều có khối lượng **gấp `3.0–3.8x` giai đoạn tích lũy đầu kỳ**. Riêng phiên `12-28` dù ngoại mua ròng `+6.81 tỷ`, giá vẫn đóng cửa giảm **`-5.41%`** sát đáy phiên `14,700` → chưa có tín hiệu hấp thụ cung giải chấp nội địa.
  3. **Điểm cân bằng ngắn cần chờ:** Quan sát phiên giữ vững vùng **`14,500 – 15,000`** kèm nến rút chân và thanh khoản giảm về dưới `8M CP/phiên` để xác nhận kết thúc nhịp bán tháo.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Theo dõi tạo đáy (`Watch Accumulation`):** **`14,500 – 15,000`** (đáy 52W `14,700`).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`17,280 – 19,005`** (`MA20` `17,283` → `POC 60D` `18,390–18,698`). Vượt `17,300` kèm `KL > 10M CP` xác nhận thoát nhịp giảm cấp tốc.
- **Mục tiêu trung hạn (Target):** **`19,740 – 21,980`** (`POC 120D` / `MA200`).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`14,500`** kèm `KL > 13M CP`.

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:**
   - **Biến động giá & độ nhạy beta rất cao:** `ATR(14) = 4.35%` (gấp `2.9x` VNINDEX); drawdown 52W đã chạm **`-52.38%`**.
   - **Pha loãng `ROE` sau tăng vốn lớn:** Số CP tăng `3.46x` trong 5 năm kéo `ROE` xuống `8.08%`, khiến cổ phiếu cần thời gian hấp thụ cung cổ phiếu mới và tăng quy mô lợi nhuận tương xứng.
   - **Chi phí tài chính tăng nhanh (`+43.9%` Q4/25 → Q3/26):** Cần theo dõi `spread` cho vay margin trong năm 2027.
   - **Kỹ thuật chưa xác nhận tạo đáy:** `RSI(14) = 20.69`, đóng cửa sát đáy ngày `14,850` với `KL` cao.
2. **Đề xuất vị thế (`SATELLITE` — Watchlist):**
   - **DUY TRÌ TRONG `WATCHLIST` (`is_active = true`, `group_type = 'SATELLITE'`).** VCI là lựa chọn **an toàn nhất về chất lượng tài sản** (`FVTPL / VCSH = 25.0%`) trong nhóm chứng khoán Watchlist, định giá **`P/B ex-MI = 1.01x`** (chiết khấu `-42%` so với TB 5Y).
   - **Điều kiện giải ngân:** Không bắt dao rơi; chờ **tín hiệu tạo đáy rõ ràng trên `14,500`** (rút chân + cạn cung) hoặc vượt lại `MA20` (`17,280`) khi chế độ thị trường (`market_regime_weekly`) cải thiện.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/E (ex-MI) 12.21x`, `P/B (ex-MI) 1.01x` (giá `14,850`, yield `5.05%`) | **Active (`WATCHLIST / SATELLITE`)** | Nâng cấp đầy đủ chuẩn `06_thesis_report_guide.md` & mẫu `SSI.md` (FY2021–Q3/2026, 3 trụ cột DT, chất lượng TS, cổ tức, 5 quỹ, VP 60–500D, VSA 10P) |
