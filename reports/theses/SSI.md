# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — SSI

> **Mã cổ phiếu:** `SSI` — Công ty Cổ phần Chứng khoán SSI (SSI Securities Corporation)
> **Phân loại doanh nghiệp:** `FINANCIAL — SECURITIES` (Doanh nghiệp Tài chính / Công ty Chứng khoán đầu ngành)
> **Nhóm danh mục neo-fund:** `SATELLITE` (Watchlist — `market_tickers.is_watchlist = true`, bảng `watchlist` `is_active = true`)
> **Lưu ý quy chế:** Thuộc sleeve `SATELLITE` / `WATCHLIST`, **chịu** quy tắc quản trị rủi ro và giới hạn tỷ trọng theo chế độ thị trường (`market_regime_weekly`) của `neo-fund`.
> **Kỳ dữ liệu cơ bản (Supabase):** FY2021–FY2025 & Q4/2025–Q3/2026 (`financial_fundamentals`, `report_date` mới nhất `2026-09-30`)
> **Kỳ dữ liệu giá & kỹ thuật (Supabase):** `2021-01-04` → `2026-12-28` (`market_prices_daily`)
> **Ngày lập / nâng cấp báo cáo:** `2026-12-29`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| Chỉ tiêu nhanh | Giá trị | Nguồn kiểm chứng Supabase |
| :--- | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **16,150 VND** | `market_prices_daily` (**ngay đáy 52W**) |
| Số CP lưu hành (Q3/2026) | **3,000.50 triệu CP** | `financial_fundamentals.raw_json->'statistics'->>'numberOfSharesMktCap'` |
| Vốn hóa ước tính tại `2026-12-28` | **48,458.1 tỷ VND** | `16,150 × 3,000.50M` |
| Doanh thu TTM / LNST CĐ mẹ TTM | **13,266.5 / 4,451.4 tỷ VND** | Tổng Q4/2025 → Q3/2026 (`isa3`, `isa22`) |
| `P/E` (**ex-MI**) / `P/B` (**ex-MI**) | **10.89x / 1.24x** | EPS TTM **1,484 VND**; BVPS **13,038 VND** (`bsa210 = 230.7 tỷ`, 0.59% VCSH) |
| `ROE` / `ROA` / `ROIC` (Q3/2026 TTM) | **11.78% / 4.72% / 9.44%** | `statistics.roe`, `roa`, `roic` |
| Dư nợ Margin / VCSH (`bss215 / bsa78`) | **38,293.9 tỷ (97.3%)** | Trần pháp lý 200% — còn dư địa mở rộng **>40 nghìn tỷ** |
| Tài sản `FVTPL` / Tổng tài sản (`bsa6 / bsa53`) | **44,310.8 tỷ (47.2%)** | Tương đương **112.6% VCSH** |
| Tỷ suất cổ tức tiền mặt (tại `16,150`) | **6.19%/năm** | Duy trì đều đặn **`1,000 VND/CP`** suốt FY2021–FY2025 |
| Thanh khoản TB 20 phiên | **294.44 tỷ VND/phiên** | `market_prices_daily` (siêu thanh khoản, rổ VN30) |
| Đồng thuận Quỹ tổ chức (`2026-11-30`) | **20 quỹ** nắm giữ | `analytics.v_fund_consensus_holdings` (**318.00M CP**, ~6,112.1 tỷ) |

**Luận điểm cốt lõi:**
SSI là công ty chứng khoán đầu ngành với **quy mô vốn chủ sở hữu số 1 thị trường (`39,352.5 tỷ VND`)**, tổng tài sản **`93,827.1 tỷ`**, thanh khoản siêu cao (**`294.4 tỷ/phiên`**) và sự đồng thuận lớn từ các quỹ tổ chức (**20 quỹ**, nắm giữ **`318.00 triệu CP`**, chiếm ~10.6% cổ phiếu lưu hành). Động lực lợi nhuận đã chuyển dịch tích cực sang **hai trụ cột ổn định là Cho vay Margin (`4,355.0 tỷ TTM`, tăng liên tục) và Tự doanh/Thu nhập cố định `FVTPL` (`net +3,132.4 tỷ TTM`)**, giúp `LNST CĐ mẹ` TTM đạt **`4,451.4 tỷ VND`** (tăng `2.62x` so với đáy FY2022). Sau chuỗi tăng vốn lớn 2024–2026 và nhịp giảm **`-42.3%`** từ đỉnh 52W (`27,976`), cổ phiếu đã chiết khấu về **`P/B ex-MI = 1.24x`**, **`P/E ex-MI = 10.89x`**, **tỷ suất cổ tức tiền mặt ~`6.19%`** — vùng định giá hấp dẫn cho theo dõi trung dài hạn. Tuy nhiên, kỹ thuật ngắn hạn đang rơi rất dốc về **đáy 52W `16,150`** (`RSI14 = 28.89`, thủng xa `MA20 18,168`), nên **ưu tiên chờ tín hiệu cân bằng / tạo đáy rõ ràng trước khi giải ngân**.

---

## 2. Phân tích Cơ bản (Đặc thù Công ty Chứng khoán)

### 2.1. Quy mô Thu nhập, Cơ cấu Doanh thu & Tăng trưởng (FY2021 – FY2025 & Q4/2025–Q3/2026)

*Đơn vị: tỷ VND*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 | **TTM (Q4/25–Q3/26)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Tổng doanh thu HĐ (`isa3`)** | 7,443.2 | 6,335.8 | 7,157.7 | 8,529.3 | 12,930.7 | 3,601.8 | 3,178.1 | 3,318.6 | 3,168.0 | **13,266.5** |
| Lãi từ tài sản `FVTPL` (`iss115`) | 2,325.2 | 2,020.3 | 3,166.9 | 4,021.6 | 6,160.8 | 1,614.0 | 1,278.1 | 1,422.0 | 1,378.0 | **5,692.1** |
| Lỗ từ tài sản `FVTPL` (`iss124`) | -1,342.2 | -961.6 | -656.3 | -1,458.5 | -3,081.3 | -1,094.0 | -504.3 | -448.5 | -512.9 | **-2,559.7** |
| *Lãi ròng `FVTPL` (gộp)* | *983.0* | *1,058.7* | *2,510.6* | *2,563.1* | *3,079.5* | *520.0* | *773.8* | *973.5* | *865.1* | ***3,132.4*** |
| **Lãi cho vay & phải thu (`iss120`)** | 1,570.7 | 1,800.9 | 1,568.4 | 2,079.4 | 3,562.0 | 1,098.4 | 1,049.9 | 1,091.5 | 1,115.2 | **4,355.0** |
| Doanh thu môi giới (`iss42`) | 2,519.0 | 1,706.7 | 1,502.2 | 1,667.4 | 2,344.7 | 628.5 | 606.2 | 462.2 | 348.9 | **2,045.8** |
| Chi phí hoạt động (`isa4`) | -3,154.6 | -2,704.8 | -2,434.6 | -3,288.0 | -5,107.2 | -1,750.3 | -897.9 | -892.2 | -855.3 | **-4,395.7** |
| **Lợi nhuận gộp (`isa5`)** | 4,288.6 | 3,631.0 | 4,723.1 | 5,241.3 | 7,823.6 | 1,851.5 | 2,280.3 | 2,426.4 | 2,312.6 | **8,870.8** |
| Chi phí tài chính (`iss146`) | -1,114.6 | -1,415.6 | -1,637.6 | -1,574.9 | -2,667.7 | -858.6 | -753.9 | -868.3 | -901.6 | **-3,382.4** |
| LNTT (`isa16`) | 3,365.0 | 2,109.7 | 2,848.6 | 3,543.5 | 5,083.0 | 1,003.2 | 1,593.4 | 1,529.0 | 1,388.6 | **5,514.2** |
| Lợi ích CĐTS (`isa21`) | -0.8 | -1.6 | 1.7 | 10.1 | 0.8 | 2.2 | -0.3 | 0.8 | 0.1 | **2.8** |
| **LNST CĐ mẹ (`isa22`)** | 2,695.9 | 1,699.3 | 2,292.8 | 2,704.2 | 4,106.1 | 817.5 | 1,277.9 | 1,231.1 | 1,124.9 | **4,451.4** |

**Nhận xét tăng trưởng & chất lượng doanh thu:**
- **Tăng trưởng lợi nhuận mạnh mẽ sau đáy 2022 (CAGR `+34.2%/năm` FY2022–FY2025):** `LNST CĐ mẹ` phục hồi liên tục từ **`1,699.3 tỷ` (FY2022)** → **`2,292.8 tỷ` (+34.9% YoY, FY2023)** → **`2,704.2 tỷ` (+17.9% YoY, FY2024)** → **`4,106.1 tỷ` (+51.8% YoY, FY2025)** và tiếp tục lập kỷ lục mới **`4,451.4 tỷ` TTM Q3/2026**.
- **9T/2026 vượt trội so với nền quý 4/2025:** Lũy kế 9T/2026, `LNST CĐ mẹ` đạt **`3,633.9 tỷ VND`** (bằng **88.5%** cả năm FY2025 chỉ sau 3 quý). Dù doanh thu đi ngang quanh `3,168 – 3,319 tỷ/quý`, việc **cắt giảm mạnh lỗ `FVTPL` (`iss124`) từ `-1,094.0 tỷ` (Q4/2025) xuống `-448.5 → -512.9 tỷ/quý`** đã đẩy biên lợi nhuận gộp tăng vọt từ `51.4%` (Q4/2025) lên **`71.8% – 73.1%`** trong 9T/2026.
- **Chuyển dịch cơ cấu nguồn thu mang tính cấu trúc:**
  - **Môi giới (`iss42`) suy giảm theo chu kỳ thanh khoản thị trường:** giảm từ `2,519.0 tỷ` (33.8% doanh thu FY2021) xuống còn **`2,045.8 tỷ TTM` (15.4% doanh thu)**. Riêng 3 quý đầu 2026 giảm mạnh `-44.5%` từ **`628.5 tỷ` (Q4/2025) → `606.2` (Q1) → `462.2` (Q2) → `348.9 tỷ` (Q3/2026)**.
  - **Lãi cho vay margin (`iss120`) trở thành "neo lợi nhuận" bền vững nhất:** tăng liên tục qua từng quý trong 2026 (`1,049.9 → 1,091.5 → 1,115.2 tỷ`), đạt **`4,355.0 tỷ TTM` (32.8% doanh thu)** — cao gấp **`2.4x`** năm 2022.
  - **Chi phí tài chính (`iss146`) nhích tăng theo lãi suất đầu vào:** tăng từ `-753.9 tỷ` (Q1/2026) lên **`-901.6 tỷ` (Q3/2026, `+19.6%`)** dù dư nợ vay không tăng, cho thấy **chênh lệch lãi margin (`spread`) có dấu hiệu bị nén nhẹ** ở nửa cuối năm 2026 — điểm cần giám sát ở Q4/2026.

### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vòng quay Vốn

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q4/2025 | Q1/2026 | Q2/2026 | Q3/2026 (TTM) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Biên LNG (`grossMargin`) | 57.62% | 57.31% | 65.99% | 61.45% | 60.50% | 60.50% | 61.43% | 63.89% | **66.87%** |
| Biên EBIT (`ebitMargin`) | 54.06% | 52.63% | 60.93% | 57.91% | 58.49% | 58.49% | 59.61% | 62.14% | **64.91%** |
| Biên ròng (`afterTaxProfitMargin`) | 36.21% | 26.80% | 32.06% | 33.36% | 31.76% | 31.76% | 32.55% | 33.66% | **33.57%** |
| **`ROE`** | 22.38% | 9.34% | 10.11% | 11.39% | 14.01% | 14.01% | 13.86% | 13.41% | **11.78%** |
| **`ROA`** | 6.23% | 3.30% | 3.78% | 3.97% | 4.90% | 4.90% | 4.78% | 5.00% | **4.72%** |
| **`ROIC`** | 8.87% | 6.63% | 6.57% | 6.83% | 8.20% | 8.20% | 9.07% | 9.36% | **9.44%** |

**Điểm nhấn phân tích:**
- **Biên lợi nhuận cải thiện vượt đỉnh chu kỳ 2021:** Biên gộp TTM Q3/2026 đạt **`66.87%`** (vượt FY2021 `57.62%` và FY2023 `65.99%`), biên ròng đạt **`33.57%`** — phản ánh hiệu quả quản trị rủi ro tự doanh và đòn bẩy quy mô tốt hơn hẳn giai đoạn trước.
- **`ROE` giảm ngắn hạn hoàn toàn do "hiệu ứng mẫu số" tăng vốn:** `ROE` hạ từ `14.01%` (FY2025) về **`11.78%`** (Q3/2026) không phải vì lợi nhuận yếu, mà do **VCSH tăng vọt `+22.7%` lên `39,352.5 tỷ`** (nhờ quyền mua 20% + riêng lẻ 5.3%). Ngược lại, **`ROIC` tiếp tục mở rộng 4 quý liên tiếp (`8.20% → 9.07% → 9.36% → 9.44%`)**, xác nhận hiệu quả sử dụng vốn lõi đang tốt lên.

### 2.3. Chất lượng Tài sản, Cơ cấu Nguồn vốn & Đòn bẩy Tài chính

*Đơn vị: tỷ VND (trừ hệ số / %)*

| Chỉ tiêu | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Q1/2026 | Q2/2026 | Q3/2026 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tổng tài sản (`bsa53`) | 50,793.1 | 52,226.4 | 69,241.3 | 73,507.3 | 94,050.0 | 93,113.7 | 96,460.6 | **93,827.1** |
| Tiền & tương đương tiền (`bsa2`) | 1,114.2 | 1,417.8 | 493.9 | 239.0 | 3,646.5 | 918.8 | 531.5 | **1,127.0** |
| **Tài sản `FVTPL` (`bsa6`)** | 12,023.1 | 30,493.1 | 44,072.2 | 42,438.1 | 38,257.7 | 42,429.2 | 44,114.1 | **44,310.8** |
| **Các khoản cho vay / Margin (`bss215`)** | 23,697.9 | 11,057.2 | 15,134.1 | 21,998.6 | 38,940.1 | 36,928.3 | 40,472.6 | **38,293.9** |
| Tổng vay nợ ngắn hạn (`bsa56`) | 31,120.9 | 27,892.3 | 43,168.9 | 45,502.0 | 60,160.5 | 51,965.7 | 54,038.3 | **51,904.4** |
| VCSH hợp nhất (`bsa78`) | 14,220.1 | 22,383.9 | 23,240.9 | 26,826.7 | 32,066.3 | 39,668.2 | 40,724.0 | **39,352.5** |
| Lợi ích CĐTS (`bsa210`) | 62.6 | 138.8 | 140.5 | 150.6 | 130.2 | 129.9 | 130.6 | **230.7** |
| **`Margin / VCSH` (Trần pháp lý: 200%)** | **166.7%** | 49.4% | 65.1% | 82.0% | **121.4%** | 93.1% | 99.4% | **97.3%** |
| **`FVTPL / VCSH`** | 84.6% | 136.2% | 189.6% | 158.2% | 119.3% | 107.0% | 108.3% | **112.6%** |
| `FVTPL / Tổng tài sản` | 23.7% | 58.4% | 63.7% | 57.7% | 40.7% | 45.6% | 45.7% | **47.2%** |
| `Tổng nợ phải trả / VCSH` (`debtToEquity`) | 2.57x | 1.33x | 1.98x | 1.74x | 1.93x | 1.35x | 1.37x | **1.38x** |
| **`Vay có lãi / VCSH` (`debtPerEquity`)** | 2.19x | 1.25x | 1.86x | 1.70x | 1.88x | 1.31x | 1.33x | **1.32x** |
| Thanh toán hiện hành (`currentRatio`) | 1.28x | 1.64x | 1.43x | 1.52x | 1.44x | 1.65x | 1.65x | **1.63x** |

**Đánh giá chất lượng tài sản & độ an toàn:**
1. **Dư địa cho vay Margin cực rộng (`97.3%` VCSH vs trần 200%):** So với thời điểm căng thẳng cuối FY2021 (`166.7%`) và FY2025 (`121.4%`), việc tăng vốn đã kéo tỷ lệ `Margin / VCSH` về mức rất an toàn **`97.3%`** — SSI còn dư địa pháp lý để mở rộng thêm **~40,400 tỷ VND** dư nợ margin khi thị trường bước vào sóng mới.
2. **Chất lượng bảng cân đối cải thiện rõ rệt:** Tổng vay nợ ngắn hạn giảm **`-8,256.1 tỷ` (`-13.7%`)** từ `60,160.5 tỷ` (cuối 2025) về **`51,904.4 tỷ`** (Q3/2026); đòn bẩy **`Vay có lãi / VCSH` giảm từ `1.88x` xuống `1.32x`**; thanh toán hiện hành tăng từ `1.44x` lên **`1.63x`**.
3. **Điểm cần giám sát (Watch-item):** Danh mục **`FVTPL` chiếm `47.2%` tổng tài sản (`44,310.8 tỷ VND`, bằng `112.6%` VCSH)** — dù phần lớn thường là tài sản thu nhập cố định (chứng chỉ tiền gửi / trái phiếu thanh khoản cao), đây vẫn là khoản mục nhạy cảm nhất với rủi ro biến động lãi suất thị trường và rủi ro tín dụng trái phiếu.

### 2.4. Định giá (`ex-MI`), Chính sách Cổ tức & Đồng thuận Quỹ tổ chức

- **Công thức chuẩn `neo-fund` (bắt buộc loại trừ lợi ích cổ đông không kiểm soát):**
  - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares = 4,451.4 tỷ / 3,000.50M = 1,484 VND` → **`P/E (ex-MI) = 16,150 / 1,484 = 10.89x`**.
  - `BVPS (ex-MI) = (bsa78 - bsa210) / shares = (39,352.5 - 230.7) tỷ / 3,000.50M = 13,038 VND` → **`P/B (ex-MI) = 16,150 / 13,038 = 1.24x`**.
  - *Kiểm chứng MI:* `bsa210 = 230.7 tỷ VND` (chỉ `0.59%` VCSH hợp nhất) và `isa21 = 2.8 tỷ TTM` (`0.06%` LNST), do đó tác động của lợi ích CĐTS là không đáng kể.
- **Định giá lịch sử 5 năm (Vietcap `statistics`, FY2021–FY2025):**
  - `P/B`: dao động **`1.16x – 2.23x`** (FY2021 `1.23x`, FY2022 `2.20x`, FY2023 `1.69x`, FY2024 `2.23x`, FY2025 `1.16x`). Tại `16,150 VND`, **`P/B (ex-MI) = 1.24x`** đang nằm **sát đáy 5 năm** (chỉ cao hơn đáy FY2025 `+6.9%`).
  - `P/E`: dao động **`6.87x – 29.37x`** (FY2025 `9.53x`, TB 4 năm 2022–2025 `19.79x`). Tại **`10.89x`**, `P/E` phản ánh kỳ vọng rất thận trọng của thị trường về thanh khoản ngắn hạn.
- **Chính sách cổ tức & lịch sử tăng vốn (`corporate_events`, 2021–2026):**

| Ngày GDKHQ (`ex_date`) | Loại sự kiện | Chi tiết |
| :---: | :--- | :--- |
| `2026-08-17` | **Cổ phiếu thưởng + Tiền mặt** | **20.0% CP thưởng** + **1,000 VND/CP** (năm 2025) |
| `2026-06-15` | ESOP | Phát hành cho CBCNV tỷ lệ **0.4%** |
| `2025-12-08` | **Quyền mua CP** | Quyền mua cho CĐ hiện hữu tỷ lệ **20.0%** |
| `2025-09-25` | Cổ tức tiền mặt | **1,000 VND/CP** (năm 2024) |
| `2025-08-29` | Phát hành riêng lẻ | Tỷ lệ **5.27%** |
| `2024-09-23` | **Cổ phiếu thưởng + Tiền mặt** | **20.0% CP thưởng** + **1,000 VND/CP** (năm 2023) |
| `2023-06-20` | Cổ tức tiền mặt | **1,000 VND/CP** (năm 2022) |
| `2022-06-22` | **Quyền mua CP + Tiền mặt** | Quyền mua **50.0%** + **1,000 VND/CP** (năm 2021) |

  - **Điểm sáng cổ tức:** SSI duy trì chính sách **cổ tức tiền mặt cực kỳ nhất quán `1,000 VND/CP/năm` suốt 5 năm liên tiếp (FY2021–FY2025)**. Tại thị giá `16,150 VND`, **tỷ suất cổ tức tiền mặt đạt `~6.19%/năm`** — cao ngang ngửa lãi suất tiết kiệm ngân hàng, tạo bộ đệm giá trị rất tốt ở vùng đáy.
  - *Lưu ý kỹ thuật:* Số lượng CP lưu hành đã tăng **gấp `3.02x` trong 5 năm** (từ `992.76M` FY2021 lên `3,000.50M` Q3/2026). Các đợt GDKHQ gần nhất (`2025-12-08` quyền mua 20% và `2026-08-17` CP thưởng 20% + tiền mặt 1,000 VND) là nguyên nhân làm gia tăng nguồn cung pha loãng ngắn hạn.
- **Đồng thuận Quỹ tổ chức (`analytics.v_fund_consensus_holdings`, kỳ `2026-11-30`):**
  - **20 quỹ** cổ phiếu/ETF nắm giữ tổng cộng **`318.00 triệu CP`** (giá trị thị trường **`6,112.1 tỷ VND`**, tương đương **~10.60%** vốn điều lệ), tỷ trọng TB **`5.17%`** (cao nhất **`15.79%`** tại `FUEVCDIV`).
  - **Top các quỹ nắm giữ lớn nhất:**

| Quỹ tổ chức (`fund_code`) | Số CP nắm giữ | Giá trị thị trường (tỷ VND) | Tỷ trọng danh mục |
| :--- | ---: | ---: | :---: |
| `CHINA TRUST VN` | 230,343,489 | 4,399.56 | 4.30% |
| `VNM-ETF` | 20,826,391 | 397.78 | 3.65% |
| `FUBON FTSE VN` | 16,018,982 | 305.96 | 4.09% |
| `FUESSVFL` | 1,874,032 | 35.79 | 5.77% |
| `TCFIN` | 1,481,326 | 28.29 | 4.94% |
| `CGS FULLGOAL` | 1,037,201 | 19.81 | 7.26% |
| `FUEVCDIV` | 506,800 | 9.68 | **15.79%** |
| `PREMIA VIETNAM ETF` | 291,544 | 5.57 | 4.49% |
| `TCFF` | 240,000 | 4.58 | 3.97% |
| `GDEGF` | 230,000 | 4.39 | **10.84%** |

  - *Nhận xét:* Khối ETF ngoại (`CHINA TRUST VN`, `VNM-ETF`, `FUBON FTSE VN`, `FUESSVFL`, `CSOP FTSE VN`, `XTRACKERS`) chiếm áp đảo trong danh sách cổ đông tổ chức, khiến SSI **rất nhạy với dòng vốn rút/nạp ETF và câu chuyện nâng hạng thị trường**.

---

## 3. Phân tích Kỹ thuật & Volume Profile (`2026-12-28`)

### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối

| Chỉ báo | `SSI` | `VNINDEX` | Chênh lệch / Nhận xét |
| :--- | :---: | :---: | :--- |
| Giá đóng cửa (`2026-12-28`) | **16,150** | — | **Ngay đáy 52 tuần** (`16,150`) |
| `MA20` / `MA50` / `MA100` / `MA200` (đã ĐC) | **18,168 / 19,147 / 19,687 / 20,575** | — | Cách `MA20` **`-11.1%`**, `MA200` **`-21.5%`** (giảm rất dốc) |
| Đỉnh / Đáy 52 tuần (đã ĐC) | **27,976 / 16,150** | — | Drawdown **`-42.27%`** từ đỉnh 52W |
| `RSI(14)` (SMA) | **28.89** | **22.06** | **Vùng quá bán sâu**, dù còn khỏe nhẹ hơn VNINDEX (+6.8 điểm) |
| `ATR(14)` | **557 VND (3.45%)** | 23.57 pts (1.51%) | **Biến động cao gấp 2.3x thị trường chung** |
| Lợi suất `1W` / `1M` / `3M` | **-9.78% / -14.55% / -19.85%** | -3.81% / -5.86% / -12.42% | Yếu hơn VNINDEX rõ rệt ở mọi khung ngắn hạn |
| Lợi suất `6M` / `YTD` / `1Y` / **`3Y`** | **-24.04% / -33.21% / -34.40% / -9.80%** | -16.07% / -12.75% / -12.14% / +41.44% | **Underperform nặng nề** (-51.2% so với VNINDEX trong 3Y) |
| Thanh khoản TB 20 phiên | **263.46 tỷ VND/phiên** | — | Siêu thanh khoản |
| Dòng tiền khối ngoại `20D` / `60D` / `1Y` | **+119.47 / -151.77 / -1,641.51 tỷ** | — | **Đảo chiều mạnh: ngoại quay lại mua ròng `+119.47 tỷ` trong 20D** (`20/20`, `60/60`, `250/250` phiên đủ dữ liệu) |

### 3.2. Bản đồ Volume Profile (50 mức giá / 50 bins, Value Area 70%, tính bằng `VolumeProfileCalculator` tại `2026-12-28`)

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (% KL) | Cụm `LVN` chính (% KL) | Ý nghĩa cung–cầu |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **60D** | 18,769 | **19,690** | 20,612 | 18,769–20,515 (69.95%) | **16,150–17,993 (9.24%)**; 20,612–21,000 (2.56%) | 70.0% KL 3 tháng dồn tại `18.8–20.5k`; dưới `17,993` là `LVN` trượt giá mạnh |
| **120D** | 18,214 | **20,096** | 20,642 | 18,821–20,521 (56.86%) | **16,150–17,971 (5.32%)**; 21,613–22,221 (1.62%) | Giá dưới xa `VAL 120D`; vùng cung kẹp lõi `18.8–20.5k` (56.9% KL) |
| **250D (1Y)** | 18,042 | **21,471** | 23,718 | 20,880–22,299 (22.97%); 19,461–20,644 (18.72%); 22,772–23,245 (5.89%) | **16,150–18,042 (2.56%)**; 26,793–27,976 (1.93%) | **Khoảng trống `LVN` 1 năm rất mỏng `16,150–18,042` (chỉ 2.56% KL)**; kháng cự lớn `19.5–22.3k` |
| **500D (2Y)** | 16,316 | **18,851** | 25,442 | 24,428–26,456 (19.47%); 18,344–19,358 (10.84%); 21,048–21,724 (6.16%); **16,316–16,992 (6.10%)** | **14,627–15,978 (0.97%)**; 26,794–27,470 (1.72%); 30,512–31,526 (0.85%) | Giá `16,150` vừa **thủng nhẹ `VAL 500D` (`16,316`)**, dưới `15,978` là `LVN` siêu mỏng về `14.6k` |

**Nhận xét cấu trúc cung–cầu tại `2026-12-28`:** Giá đóng cửa **`16,150`** nằm **dưới `VAL` của cả 4 khung (`60D: 18,769`, `120D: 18,214`, `250D: 18,042`, `500D: 16,316`)**. Đà rơi nhanh qua vùng **`16,150–18,042` là do đây là `LVN` siêu mỏng** (chỉ 2.56% KL cả năm). Điểm tựa duy nhất sát giá là **cụm `HVN` 500D tại `16,316–16,992` (6.10% KL)**; nếu đánh mất dứt khoát **`16,000`**, phía dưới là **`LVN` rỗng `14,627–15,978` (0.97% KL)** rất dễ trượt giá. Ở chiều hồi, vùng **`18,770–20,520`** (`POC 60D/120D/500D`) là kháng cự cực dày.

### 3.3. Hành động giá & VSA 10 phiên gần nhất (`2026-12-15` → `2026-12-28`)

| Ngày | Mở | Cao | Thấp | Đóng | KL (triệu CP) | GT khớp (tỷ) | Ngoại ròng (tỷ) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-12-15` | 18,250 | 18,500 | 18,150 | 18,500 | 11.62 | 200.07 | **+56.74** |
| `2026-12-16` | 18,250 | 18,800 | 18,250 | 18,500 | 12.21 | 208.18 | **+27.48** |
| `2026-12-17` | 18,550 | 18,650 | 18,350 | 18,350 | 8.66 | 130.52 | +0.51 |
| `2026-12-18` | 18,400 | 18,500 | 18,100 | 18,100 | 16.51 | 200.87 | +2.59 |
| `2026-12-21` | 18,150 | 18,300 | 17,900 | 17,900 | 15.93 | 265.65 | **+48.36** |
| `2026-12-22` | 17,850 | 18,450 | 17,650 | 18,200 | 19.84 | 331.96 | **+53.22** |
| `2026-12-23` | 18,050 | 18,200 | 17,800 | 17,800 | 11.95 | 162.47 | -3.11 |
| `2026-12-24` | 17,650 | 17,800 | 17,000 | 17,000 | **33.16** | **571.95** | +0.16 |
| `2026-12-25` | 16,900 | 17,350 | 16,600 | 16,900 | **30.33** | 344.20 | -4.12 |
| `2026-12-28` | 16,900 | 17,100 | 16,150 | 16,150 | 23.74 | 392.86 | **+27.02** |

- **Đọc vị VSA & Cấu trúc cung–cầu (tổng ngoại ròng 10 phiên: **`+208.86 tỷ VND`**, đủ `10/10` phiên):**
  1. **Khối ngoại gom ròng rất mạnh ngược chiều giá giảm:** Khối ngoại **mua ròng 8/10 phiên** với tổng cộng **`+208.86 tỷ VND`**, nổi bật ở các phiên **`12-15` (`+56.74 tỷ`)**, **`12-22` (`+53.22 tỷ`)**, **`12-21` (`+48.36 tỷ`)**, **`12-16` (`+27.48 tỷ`)** và **`12-28` (`+27.02 tỷ`)**; chỉ bán rất nhẹ ở `12-23` (`-3.11 tỷ`) và `12-25` (`-4.12 tỷ`). Điều này chứng minh **áp lực rơi xuyên `18,000 → 16,150` hoàn toàn đến từ lực xả nội (call margin / cắt lỗ)**.
  2. **Xuất hiện `Selling Climax` sơ bộ nhưng chưa xác nhận hấp thụ hoàn toàn:** Hai phiên `12-24` (`KL 33.16M CP`, `571.95 tỷ`) và `12-25` (`KL 30.33M CP`, `344.20 tỷ`) có KL gấp ~2.5–3x đầu kỳ. Phiên `12-28` dù KL giảm còn `23.74M CP` và **ngoại hấp thụ `+27.02 tỷ`**, giá vẫn đóng cửa thấp nhất phiên tại `16,150` (`-4.44%`) → cần ít nhất 1–2 phiên **nến rút chân / giữ vững `16,000` kèm `KL` cạn dần** để xác nhận tạo đáy ngắn hạn.

### 3.4. Bản đồ Vùng giá Chiến lược

- **Vùng hỗ trợ / Theo dõi tạo đáy (`Watch Accumulation`):** **`16,000 – 17,160`** (đáy 52W `16,150` & biên dưới vùng `HVN 500D`).
- **Vùng kháng cự ngắn / Điểm kích hoạt hồi phục:** **`18,170 – 20,030`** (`MA20` `18,168` → `POC 60D` `18,818–19,060` → `POC 120D` `19,489–19,792`). Vượt `18,500` kèm `KL > 20M CP` xác nhận thoát nhịp bán tháo; vượt `20,030` mới đảo chiều trung hạn.
- **Mục tiêu trung hạn (Target):** **`20,600 – 22,060`** (`MA200` `20,575` & `POC 250D`).
- **Ngưỡng cảnh báo kỹ thuật (Invalidate nền):** Đóng cửa thủng dứt khoát **`16,000`** kèm khối lượng cao (>25M CP).

---

## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`

1. **Rủi ro trọng yếu:**
   - **Độ nhạy beta cao & tính chu kỳ mạnh:** `ATR(14) = 3.45%` (gấp `2.3x` VNINDEX); lợi nhuận môi giới giảm `-44.5%` từ Q4/2025 → Q3/2026 phản ánh trực tiếp nhịp chững của thanh khoản thị trường.
   - **Áp lực `spread` cho vay & rủi ro danh mục `FVTPL`:** Chi phí tài chính Q3/2026 tăng `+19.6%` so với Q1/2026 (`753.9 → 901.6 tỷ`); `FVTPL` chiếm `47.2%` tổng tài sản (`44,310.8 tỷ`).
   - **Cung pha loãng & dòng vốn ETF:** 20 quỹ nắm `318.00M CP` (nhiều ETF thụ động) cùng lịch sử tăng vốn liên tục (`3.02x` số CP trong 5 năm) gây áp lực cung mỗi khi thị trường rút vốn.
   - **Kỹ thuật chưa tạo đáy:** Giá đóng cửa thấp nhất 52W (`16,150`), `RSI(14) = 28.89` quá bán sâu nhưng chưa có nến đảo chiều xác nhận.
2. **Đề xuất vị thế (`SATELLITE` — Watchlist):**
   - **DUY TRÌ TRONG `WATCHLIST` (`is_active = true`, `group_type = 'SATELLITE'`).** Nền tảng cơ bản (vốn CSH số 1 `39.4k tỷ`, dư địa margin >40k tỷ, tỷ suất cổ tức tiền mặt **`6.19%`**, `P/B ex-MI = 1.24x` sát đáy 5 năm) đang rất hấp dẫn về mặt định giá.
   - **Chiến lược giải ngân:** Không bắt dao rơi trong nhịp bán tháo; **chờ phiên xác nhận giữ vững `16,000` (rút chân + cạn cung) hoặc vượt lại `MA20` (`18,170`)** kèm chế độ thị trường (`market_regime_weekly`) cải thiện trước khi mở vị thế `SATELLITE`.

---

## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)

| Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú |
| :---: | :---: | :--- | :---: | :--- |
| Q3/2026 | `2026-12-29` | `P/E (ex-MI) 10.89x`, `P/B (ex-MI) 1.24x` (giá `16,150`, yield tiền mặt `6.19%`) | **Active (`WATCHLIST / SATELLITE`)** | Nâng cấp toàn diện theo chuẩn `MBB.md`: đầy đủ FY2021–Q3/2026, chất lượng tài sản (`Margin/VCSH`, `FVTPL`), cổ tức (`corporate_events`), đồng thuận 20 quỹ, VP 60–500D & VSA 10 phiên |
