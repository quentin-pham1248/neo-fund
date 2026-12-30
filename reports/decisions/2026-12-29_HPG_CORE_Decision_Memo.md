# BẢN GHI NHỚ QUYẾT ĐỊNH ĐẦU TƯ (DECISION MEMO)
## Đề xuất Khởi tạo Vị thế Cổ phiếu **HPG** — Hợp phần **CORE** (`CORE_DIAMOND10_HPG_EW`)

---

## 1. Metadata & Tóm tắt Điều hành (Executive Summary)

### 1.1. Thông tin Hồ sơ

| Hạng mục | Chi tiết |
| :--- | :--- |
| **Mã hồ sơ** | `DM-2026-12-29-HPG-CORE` |
| **Ngày lập** | `2026-12-29` |
| **Đối tượng đánh giá** | **HPG** (CTCP Tập đoàn Hòa Phát — HOSE) |
| **Tiểu danh mục (Sleeve)** | **`CORE`** — rổ tự quản `CORE_DIAMOND10_HPG_EW` (10 mã đều 10%/mã) |
| **Trạng thái quỹ hiện tại** | `NAV = 0 VND` \| Tiền mặt `100%` \| `CORE = 0.00%` \| `SATELLITE = 0.00%` (tại `2026-12-28`, `web/public/data/holdings.json`) |
| **Market Regime hiện hành** | **`RISK_OFF`** (`2026-W52`, chốt `2026-12-25`; VN-Index tiếp tục phá đáy ngày `2026-12-28`) |
| **Stock Profile (Pure P&V)** | **`TIGHT_SUPPLY_CONTROLLED`** *(fallback ngoài 4 rổ ngành; thanh khoản thực tế sâu `ADTV₂₀ = 306.2 tỷ`)* \| **`DEFENSIVE`** \| **`Shift: NO`** (`analytics.v_stock_profiles_latest`, `2026-12-25`) |
| **Cơ sở quy chế** | `DOC-01` (Hiến chương), `DOC-02` (Cơ cấu tổ chức), `DOC-03` (SOP-01 đến SOP-05), `config/core_basket.json` |
| **Đơn vị soạn thảo** | Agent 4 — Decision Memo Synthesizer (Tổng hợp từ Hội đồng Đầu tư AI Tầng 2) |
| **Người phê duyệt cuối cùng** | **Chủ đầu tư (Fund Principal)** — *Nguyên tắc Human-in-the-Loop* |
| **Trạng thái phê duyệt** | **ĐÃ PHÊ DUYỆT — Phương án C (`CHỜ XÁC NHẬN`, không tham gia đầu tư)** (`2026-12-29`) |

### 1.2. Tóm tắt Khuyến nghị Điều hành

> **KHUYẾN NGHỊ CHÍNH THỨC (`2026-12-29`): `CHỜ XÁC NHẬN` — KHÔNG giải ngân ngay (không mua lump-sum, không bắt dao rơi).**

| Tiêu chí | Kết luận của Hội đồng Đầu tư |
| :--- | :--- |
| **Hành động tức thời** | **`CHỜ XÁC NHẬN`** (giữ tiền mặt `100%`, chờ ổn định thị trường & nền giá mới quanh `17,800`) |
| **Đánh giá cơ bản dài hạn (HPG)** | **ỦNG HỘ** giữ vị trí thành viên trong rổ `CORE_DIAMOND10_HPG_EW` |
| **Sleeve áp dụng** | **`CORE`** (`--sleeve core`) — **tuyệt đối không gắn nhầm sang `SATELLITE`** |
| **Tỷ trọng mục tiêu chuẩn** | **`10.0%` của `CORE`** = **`4.0%` Tổng Vốn tự có** (khi `CORE` đủ `40%` NAV) |
| **Đòn bẩy Margin** | **`0%`** (bắt buộc trong trạng thái `RISK_OFF`) |
| **Trạng thái `SATELLITE`** | **`100%` tiền mặt** (cấm mở vị thế mới, Ngân hàng `SATELLITE` = `0%` trong `RISK_OFF`) |
| **Mức độ tự tin** | **Trung bình – Thận trọng** (cơ bản mạnh & định giá `P/E 5.48x / P/B 1.01x` rất rẻ tại `17,800`, nhưng bị chặn bởi `RISK_OFF` và HPG vừa phá nền `19,350` rơi vào `LVN`) |
| **Phương án ưu tiên khi mở khóa** | **Phương án B** — Giải ngân **đồng bộ cả rổ 10 mã `CORE_DIAMOND10_HPG_EW`** (`40%` NAV, mỗi mã `4.0%`) thay vì mua đơn lẻ riêng HPG |

### 1.3. Ba Điều kiện Mở khóa Tối thiểu

Hội đồng chỉ chuyển khuyến nghị từ **`CHỜ XÁC NHẬN`** sang kích hoạt giải ngân chia nhịp (`tranche`) khi đáp ứng đồng thời:
1. **Xác nhận giá khớp mới nhất (`SOP-04`):** Dữ liệu Supabase đã đồng bộ đầy đủ đến phiên **`2026-12-28` (`17,800 VND`, cập nhật `08:24 ICT` ngày `29/12`)**; cần kiểm tra thêm giá phiên `2026-12-29` khi pipeline sáng hôm sau hoàn tất (nếu giải ngân sau `29/12`).
2. **Ổn định thị trường chung:** `VN-Index` ngừng tạo đáy mới dưới **`1,556.94`** trong tối thiểu **2–3 phiên liên tiếp** *hoặc* xuất hiện tín hiệu **`Stopping Volume` / `Spring`** kèm shadow benchmark **`FUEVFVND`** chững đà rơi.
3. **Xác nhận nền giá mới của HPG:** Do nền cũ `19,350` đã bị phá vỡ, cần thấy HPG ngừng rơi dưới `17,800` (hoặc tạo cụm hấp thụ rõ nét trong vùng `LVN 500D: 15,845–18,886`) thay vì bán tháo đóng cửa thấp nhất phiên.

---

## 2. Bối cảnh Thị trường & Đánh giá Market Regime

*(Nguồn: `market-analyst` `#7`, `#10`; phản biện `risk-critic` `#9`; dữ liệu gốc: `reports/weekly/2026-W52.md`, `reports/daily/2026-12-21.md` → `2026-12-28.md`)*

### 2.1. Bức tranh Thị trường Chung (Cuối tháng 12/2026)

| Chỉ tiêu | Giá trị mới nhất | Ngày dữ liệu / Nguồn | Đánh giá |
| :--- | ---: | :--- | :--- |
| **VN-Index** | **`1,556.94`** (`-1.03%`/ngày; **`-3.81%`** từ `21/12`) | `2026-12-28` (`daily/2026-12-28.md`) | Phá thủng đáy ngắn hạn `1,571.11` (`24/12`) |
| **VN-Index chốt tuần W52** | `1,573.14` (`-2.81%`/tuần; MDD `-2.99%`) | `2026-12-25` (`weekly/2026-W52.md`) | Suy yếu rõ rệt |
| **VN30** | `1,667.97` | `2026-12-25` (`weekly/2026-W52.md`) | Nhóm trụ chịu áp lực bán mạnh |
| **MA20 / MA50 / MA200 (VN-Index)** | `1,643.57` / `1,690.37` / `1,765.95` | `2026-12-25` (`weekly/2026-W52.md`) | Tại `25/12`: dưới MA20 (`-4.29%`), MA50 (`-6.94%`), MA200 (`-10.92%`) |
| **Distribution Days (25 phiên)** | **`7`** (ngưỡng cảnh báo `>= 5`) | `2026-12-25` (`weekly/2026-W52.md`) | Áp lực phân phối cao |
| **Breadth (`% > MA50`)** | **`9.0%`** (ngưỡng yếu `< 30%`) | `2026-12-25` (`weekly/2026-W52.md`) | Độ rộng cực yếu |
| **Market Regime** | **`RISK_OFF`** | `2026-W52` (`2026-12-25`) | **Margin tối đa = `0%`** |
| **VSA/Wyckoff tích cực / thận trọng** | `Không` / `Không` | `2026-12-25` (`weekly/2026-W52.md`) | Chưa có tín hiệu tạo đáy |
| **`FUEVFVND` (shadow benchmark Core)** | **`-6.23%`** (lũy kế `21/12–28/12`) | `2026-12-28` (`daily/2026-12-28.md`) | Yếu hơn VN-Index **`-2.42%`** trong cùng kỳ |
| **`FUEVFVND` Volume Profile 250D** | `VAL 28,562` \| `POC 29,243` \| `VAH 36,734` | `2026-12-25` (`weekly/2026-W52.md`) | 3 HVN, 7 LVN |

### 2.2. Diễn biến Liên tiếp (`2026-12-21` → `2026-12-28`)

| Ngày | VN-Index | Biến động ngày | VN-Index lũy kế | `FUEVFVND` lũy kế | Regime hiển thị |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `2026-12-21` | `1,618.66` | — | `+0.00%` | `+0.00%` | `NEUTRAL` (chưa chốt W52) |
| `2026-12-22` | `1,619.59` | `+0.06%` | `+0.06%` | `-0.35%` | `NEUTRAL` |
| `2026-12-23` | `1,605.59` | `-0.86%` | `-0.81%` | `-1.43%` | `NEUTRAL` |
| `2026-12-24` | `1,571.11` | **`-2.15%`** | `-2.94%` | `-3.44%` | `NEUTRAL` |
| `2026-12-25` | `1,573.14` | `+0.13%` | `-2.81%` | `-3.41%` | **`RISK_OFF`** (W52) |
| `2026-12-28` | **`1,556.94`** | **`-1.03%`** | **`-3.81%`** | **`-6.23%`** | `RISK_OFF` (snapshot `25/12`) |

### 2.3. Đánh giá VSA/Wyckoff, Ghi chú Weekly & Phản biện Timing
- **Xu hướng giá:** Thị trường đang tiếp diễn pha suy yếu (`Markdown`), **chưa xuất hiện `Stopping Volume` hay tín hiệu tạo đáy**. Nhịp chững nhẹ `+0.13%` ngày `25/12` bị phủ nhận hoàn toàn ngày `28/12` khi VN-Index thủng đáy `1,571.11`. Áp lực bán lan sang cả cổ phiếu trụ khỏe nhất (`MSB` từ `Above MA20`/RSI `69.6` ngày `22/12` rơi về `Below MA20`/RSI `52.2` ngày `28/12`), trong khi nhóm `BEARISH` dày đặc mã quá bán kèm thanh khoản cao (`DXG` RSI `28.9` VolRatio `1.99x`, `DSE` RSI `29.6` VolRatio `1.55x`, `CII` RSI `16.8`).
- **Đà rơi tăng tốc ở rổ Core (`#10`):** Riêng phiên `28/12`, ước tính **`FUEVFVND` giảm khoảng `-2.92%`** (từ lũy kế `-3.41%` xuống `-6.23%`), gần gấp 3 lần mức giảm của `VN-Index` (`-1.03%`). Điều này cho thấy lực bán đang tập trung trực diện vào rổ vốn hóa lớn của `CORE`.
- **Lưu ý phiên biến động mạnh giữa kỳ (`2026-12-28`):** `VN-Index` giảm `-1.03%` phá đáy ngắn hạn `1,571.11`, `FUEVFVND` ước tính giảm `-2.92%` — có khả năng làm xấu thêm điều kiện thị trường ở kỳ đánh giá tuần tiếp theo (`2027-W01`).
- **Chuyển biến lập trường Vòng 1 → Vòng 2:** Ban đầu `#7` đề xuất có thể thăm dò nhỏ một tranche đầu tiên cho `CORE` để lấy giá chiết khấu. Sau phản biện của `@risk-critic` (`#9`), `@market-analyst` (`#10`) **điều chỉnh sang `CHỜ XÁC NHẬN`** vì tính bất đối xứng rõ rệt: nếu thị trường bất ngờ bật `+3%` đến `+5%` trong 2–3 phiên tới, chi phí cơ hội trên tỷ trọng `4.0%` HPG chỉ tương đương **`0.12%–0.20%` NAV toàn quỹ**, rất nhỏ so với rủi ro drawdown ngay ngày đầu mở sổ.

---

## 3. Phân tích Cơ bản, Định giá & Kỹ thuật / Volume Profile — **HPG**

*(Nguồn: `hpg-analyst` `#8`, `#11`; dữ liệu gốc: `reports/theses/HPG.md` lập `2026-12-21`, `reports/weekly/2026-W52.md` đến `2026-12-27`, `reports/daily/2026-12-28.md`)*

### 3.1. Kết quả Kinh doanh Hiện tại & So sánh Kỳ gần nhất (`ex-MI`, Đơn vị: tỷ VND trừ ghi chú khác)

| Chỉ tiêu | `Q2/2026` | `Q3/2026` | `QoQ` | `FY2025` | `TTM (Q4/25–Q3/26)` | `TTM vs FY2025` / Ghi chú |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **Doanh thu thuần (`isa3`)** | `55,158.9` | **`62,214.2`** | **`+12.79%`** | `156,116.1` | **`216,450.4`** | **`+38.65%`**; 9T/2026: `170,274.0` (`+54.9%` YoY) |
| **Lợi nhuận gộp (`isa5`)** | `10,487.8` | **`11,922.5`** | **`+13.68%`** | `24,497.8` | **`37,172.1`** | **`+51.74%`**; biên LNG Q3 đơn lẻ đạt `19.16%` |
| **LNST CĐ mẹ (`isa22`)** | `6,371.0` | **`8,217.3`** | **`+28.98%`** | `15,453.2` | **`27,446.4`** | **`+77.61%`**; 9T/2026: `23,582.3` (`+103.5%` YoY) |
| **EBITDA (`statistics`)** | `36,500.4*` | **`42,231.0*`** | `+15.70%` | `28,898.3` | **`42,231.0`** | **`+46.14%`** (*số quý của Vietcap là TTM*) |
| **EBIT (`statistics`)** | `25,743.0*` | **`30,579.7*`** | `+18.79%` | `20,427.6` | **`30,579.7`** | **`+49.70%`**; biên EBIT TTM `14.13%` |
| **Biên LNG (TTM)** | `16.44%` | **`17.17%`** | `+0.73pp` | `15.69%` | **`17.17%`** | `+1.48pp` vs FY2025 |
| **Biên ròng (TTM)** | `12.26%` | **`12.77%`** | `+0.51pp` | `9.94%` | **`12.77%`** | Q1/2026 đột biến `17.00%` (`8,994.0 tỷ`) cần theo dõi |
| **`ROE` / `ROA` / `ROIC`** | `17.38%` / `8.91%` / `10.72%` | **`19.69%` / `10.17%` / `11.98%`** | `+2.31pp` / `+1.26pp` / `+1.26pp` | `12.69%` / `6.41%` / `9.14%` | **`19.69%` / `10.17%` / `11.98%`** | Cải thiện mạnh sau Dung Quất 2 |
| **Vòng quay vốn lưu động** | `DIO 113.3` / `CCC 80.3` | **`DIO 101.4` / `CCC 70.8`** | `-11.9` / `-9.5 ngày` | `DIO 137.4` / `CCC 91.9` | **`DIO 101.4` / `CCC 70.8`** | Giảm `21.1 ngày CCC` so với cuối FY2025 |
| **Tiền & ĐTNH / Tổng nợ vay** | `37,256.0` / `98,530.0` | **`46,126.7` / `105,736.8`** | `Q3: +23.8% / +7.3%` | `27,785.3` / `92,174.2` | — | Nợ vay `+14.71%` vs FY2025; `D/E`: `Q2 0.97x → Q3 0.90x`; `Vay/VCSH`: `0.70x → 0.71x` |
| **`Net Debt` / `Net Debt/EBITDA`** | `61,274.0` / `1.68x` | **`59,610.0` / `1.41x`** | `-2.71%` / `-0.27x` | `64,388.9` / `2.23x` | — | Giảm liên tiếp từ `2.23x` (FY2025) → `1.68x` (Q2) → `1.41x` (Q3) |
| **`CIP` (`bsa188`)** | `13,986.8` | **`16,113.3`** | `+15.20%` | `10,721.1` | — | `+50.3%` vs cuối FY2025 (cần theo dõi Capex mới) |
| **`CFO` / `Capex` / `FCF` (theo kỳ)** | `5,824.9` / `-7,033.7` / `-1,208.8` | **`8,294.6` / `-2,083.6` / `+6,211.0`** | `FCF +7,419.8` | `17,365.9` / `-25,748.3` / `-8,382.4` | **`29,500.6` / `-16,492.7` / `+13,007.9`** | **`FCF` đảo chiều dương mạnh** (`CFO/LNST = 1.07x`) |
| **Chi phí lãi vay / `ICR`** | `-1,519.6` | `-1,774.0` | `+16.74%` | `-3,114.9` / `6.56x` | **`-5,863.6` / `5.22x`** | Lãi vay tăng theo dư nợ; `ICR` TTM vẫn an toàn |
| **`MI` (`bsa210/bsa78` \| `isa21/isa20`)** | `0.61%` \| `0.83%` | **`0.52%` \| `0.58%`** | `-0.09pp` \| `-0.25pp` | `1.55%` \| `0.40%` | **`0.68%`** (`187.8/27,634.2`) | Pha loãng `MI` không đáng kể |

### 3.2. Định giá (`ex-MI`), Chính sách Cổ tức & Đồng thuận Quỹ

*Tính theo dữ liệu mới nhất trên Supabase — Giá đóng cửa **`17,800 VND` (`2026-12-28`)** | Số CP lưu hành (Q3/2026): **`8,442.96 triệu CP`** | `EPS_TTM (ex-MI)` = **`3,251 VND`** | `BVPS (ex-MI)` = **`17,624 VND`**.*

| Bội số định giá | Hiện tại (`17,800 VND`, `2026-12-28`) | TB 5 năm (FY21–FY25) | Ghi chú |
| :--- | ---: | ---: | :--- |
| **`P/E (ex-MI)`** | **`5.48x`** | `13.98x` (**`16.88x`** loại FY2021 `2.41x`) | Chiết khấu sâu nhưng cần cẩn trọng bẫy chu kỳ |
| **`P/B (ex-MI)`** | **`1.01x`** | `1.35x` | Tiệm cận giá trị sổ sách (`~-25%` vs TB 5 năm) |
| **`EV/EBITDA`** | **`4.99x`** (tự tính) | `9.12x` (**`10.74x`** loại FY2021) | Vốn hóa `150,284.7 tỷ`, `EV = 210,667.5 tỷ` |
| **`P/E (ex-MI)` chuẩn hóa** *(gọt đột biến Q1/2026)* | **`5.93x – 6.06x`** | — | Giả định biên ròng Q1 về `12%–13%` (`#11`) |

- **Chính sách cổ tức (`corporate_events`):** Cổ tức tiền mặt FY2025 **`500 VND/CP`** (GDKHQ `2026-05-11`, tỷ suất **`2.81%`** tại `17,800 VND`) kết hợp cổ tức cổ phiếu đều đặn (`2026-05-25`: **10%**, `2025-06-26`: `20%`, `2024-05-23`: `10%`, `2022`: `30%`, `2021`: `35%`).
- **Đồng thuận quỹ tổ chức (`2026-11-30`):** **`74 quỹ`** nắm `875.79 triệu CP` (~`17,631.4 tỷ VND`, ~`10.4%` CP lưu hành), tỷ trọng TB `6.19%`, cao nhất `18.91%` — **cao nhất trong rổ `CORE`** (gồm `VEOF`, `VESAF`, `VCBF-TBF`, `DCDS`, `E1VFVN30`, `FUEVN100`, `VNM-ETF`, `MSCI VN`, `Xtrackers`).

### 3.3. Kỹ thuật, Volume Profile 4 Khung & Dòng tiền Khối ngoại *(Cập nhật Supabase đến `2026-12-28`)*

- **Thị giá mới nhất (Supabase `market_prices_daily`):** **`17,800 VND`** (đóng cửa phiên **`2026-12-28`**, **`-8.01%`** so với `19,350 VND` ngày `2026-12-21`). **Nền `19,350` đã bị phá vỡ dứt khoát.**
- **Trung bình động & Động lượng (`2026-12-28`):**
  - `MA20 / MA50 / MA100 / MA200` (đã ĐC): **`19,582 / 20,331 / 20,766 / 22,191`**. So với `17,800`: nằm sâu dưới cả 4 đường (`-9.10% / -12.45% / -14.29% / -19.79%`).
  - Đỉnh / Đáy 52W (250 phiên, đã ĐC): **`26,514 / 17,800`** → drawdown **`-32.87%`**, đang đóng cửa ngay đáy 52W mới.
  - **`RSI(14)` (SMA):** Rơi từ `32.73` (`12-21`) → `26.3` (`12-25`, `2026-W52.md`) → **`22.86`** (`12-28`, quá bán sâu).
  - `ATR(14)`: **`475 VND (2.67%)`** (tăng từ `379 VND` ngày `12-21`, biên độ biến động mở rộng).
  - Hiệu suất tương đối vs `VN-Index` (`HPG.md`, đến `12-21`): 3M `+2.93pp`, 6M `-8.85pp`, 1Y `-13.61pp`, 3Y `-41.19pp`.
- **Volume Profile đầy đủ 4 khung** *(tính trực tiếp bằng `VolumeProfileCalculator` — `50 bins`, `Value Area 70%`, `as_of = 2026-12-28` trên `market_prices_daily`)*:

| Khung | `VAL` | `POC` | `VAH` | Cụm `HVN` chính (`% KL`) | Cụm `LVN` chính (`% KL`) |
| :--- | ---: | ---: | ---: | :--- | :--- |
| **`60D`** | **`19,768`** | **`19,973`** | **`21,244`** | `19,768–20,260` (`26.04%`); `20,342–21,408` (`52.79%`) | `17,800–19,686` (`11.20%`); `21,572–21,900` (`2.04%`) |
| **`120D`** | **`19,816`** | **`21,104`** | **`21,832`** | `19,816–21,608` (`66.56%`); `21,832–22,280` (`14.14%`) | `17,800–19,704` (`5.43%`); `22,504–23,400` (`3.27%`) |
| **`250D`** | **`21,983`** | **`24,161`** | **`26,340`** | `20,937–21,286` (`6.18%`); `23,377–25,120` (`49.66%`) | `17,800–19,717` (`1.92%`); `22,331–23,029` (`3.19%`); `26,166–26,514` (`1.10%`) |
| **`500D`** | **`21,225`** | **`23,915`** | **`26,605`** | `20,524–20,758` (`3.01%`); `23,097–26,137` (`57.37%`) | `15,845–18,886` (`3.21%`); `21,459–21,927` (`1.95%`); `26,371–27,541` (`2.61%`) |

  *Diễn giải cấu trúc VP:* Giá `17,800` đang rơi vào **`LVN` (vùng thanh khoản mỏng)** ở cả 4 khung (`17,800–19,717` trên `60D/120D/250D`; `15,845–18,886` trên `500D`). Phía trên là bức tường cung kẹp dày đặc tại **`19,768–21,608`** (`HVN 60D/120D`) và **`23,377–25,120`** (`HVN 250D/500D`).

- **Hành động giá, VSA & Khối ngoại 10 phiên gần nhất (`2026-12-15` → `2026-12-28`, Supabase — đã backfill full Vietcap IQ):**

| Ngày | Mở–Cao–Thấp–Đóng | KL (triệu CP) | GT khớp / Tổng GT (tỷ) | Ngoại ròng (tỷ) | Nhận xét VSA |
| :--- | :---: | ---: | ---: | ---: | :--- |
| `2026-12-15` | `19,800–20,150–19,750–20,050` | `16.23` | `318.3` / `324.3` | **`+73.52`** | Giữ nền trên `19,800`, ngoại gom mạnh |
| `2026-12-16` | `20,000–20,100–19,900–19,900` | `12.34` | `233.9` / `246.8` | `-19.27` | Thanh khoản cạn |
| `2026-12-17` | `19,900–20,000–19,900–19,900` | `11.64` | `224.2` / `232.1` | `-13.17` | Biên hẹp, đi ngang |
| `2026-12-18` | `20,000–20,050–19,800–19,800` | `13.94` | `277.4` / `277.4` | **`+76.22`** | Áp lực bán nhẹ dần, ngoại hấp thụ mạnh |
| `2026-12-21` | `19,800–19,950–19,350–19,350` | `20.26` | `370.0` / `398.8` | `+6.80` | Kiểm định đáy cũ `19,350`, đóng cửa thấp nhất phiên |
| `2026-12-22` | `19,350–19,500–19,200–19,250` | `15.28` | `276.0` / `295.3` | `+15.85` | Đóng cửa dưới `19,350` |
| `2026-12-23` | `19,250–19,300–18,850–18,900` | `16.01` | `297.7` / `305.3` | `-9.91` | Phá `19,000` |
| `2026-12-24` | `18,850–18,950–18,300–18,300` | **`25.73`** | `433.7` / `481.0` | **`+60.10`** | Bán tháo mạnh (`-3.17%`), ngoại hấp thụ |
| `2026-12-25` | `18,250–18,900–17,900–18,350` | `22.43` | `397.5` / `410.0` | `+24.82` | Rút chân nhẹ từ `17,900` |
| `2026-12-28` | `18,400–18,700–17,800–17,800` | `17.57` | `317.1` / `319.3` | **`+49.22`** | Đóng cửa thấp nhất phiên (`-3.00%`), phủ nhận nỗ lực rút chân `12-25` |

  *Tín hiệu đáng chú ý:* Dù HPG giảm mạnh về `17,800 VND` (`-11.22%` so với `20,050` ngày `12-15`), **khối ngoại vẫn mua ròng lũy kế 10 phiên đạt `+264.17 tỷ VND`** (7/10 phiên mua ròng, riêng 5 phiên cuối `+140.07 tỷ`). Tuy nhiên chưa xuất hiện nến xác nhận đảo chiều (`Stopping Volume` thành công).

### 3.4. Chân dung Nhà đầu tư & Hành vi Dòng tiền *(Pure P&V — thực hiện bởi Agent 2 cùng lúc với phân tích cơ bản & kỹ thuật)*

* **Nguồn:** `analytics.v_stock_profiles_latest` (`profile_date = 2026-12-25`) — phân loại 2 trục: **`TIGHT_SUPPLY_CONTROLLED`** *(lưu ý: nhãn fallback do HPG nằm ngoài 4 rổ ngành chuẩn, không phải cổ phiếu cô đặc/bo cung)* | **`DEFENSIVE`** | **`Shift: NO`**.
* **Cấu trúc cổ đông chi phối (suy luận từ hành vi):** HPG vận động đúng đặc trưng của **dòng tiền tổ chức và rổ chỉ số lớn** — giao dịch liên tục, đồng pha cao với thị trường chung, sổ lệnh sâu và hấp thụ tốt các nhịp xả lớn (khớp với thực tế khối ngoại vẫn kiên trì mua ròng trong lúc giá giảm). Nhờ đó, **rủi ro kẹt thanh khoản hoặc trượt giá bất thường khi giải ngân/thoát lệnh ở mức thấp**.
* **Độ nhạy rủi ro & tính cách biến động:** Thuộc nhóm **`DEFENSIVE`** — biên độ dao động ít gắt hơn thị trường chung và hiếm khi xuất hiện chuỗi trần/sàn cực đoan. Trong pha `RISK_OFF`, HPG thường có bộ đệm giảm tốt hơn nhóm đầu cơ chu kỳ nhưng cũng cần sự xác nhận của dòng tiền lớn để đảo chiều thay vì bật tăng nóng.
* **Trạng thái ngắn hạn (`Shift: NO`):** Chưa xuất hiện thay đổi tính cách đột ngột về thanh khoản hay biên độ dao động so với hồ sơ nền 1 năm — nhịp giảm hiện tại phản ánh **áp lực điều chỉnh theo bối cảnh `RISK_OFF` và vùng `LVN` mỏng**, chưa phải tín hiệu sụp đổ cấu trúc thanh khoản.
* **Hàm ý cho quyết định `CORE`:** Cấu trúc nhà đầu tư lành mạnh ủng hộ việc **giải ngân chia nhịp bình thường khi đạt 3 điều kiện mở khóa**, không lo bẫy thanh khoản hay thao túng giá ngắn hạn.

---

## 4. Tổng hợp Phản biện Độc lập (Devil's Advocate / Bear Case) & Kết quả Vòng 2

*(Nguồn: `risk-critic` `#9`, `#12`; giải trình `market-analyst` `#10` và `hpg-analyst` `#11`)*

### 4.1. Luận điểm Phản biện Trọng yếu (Bear Case)
1. **Nguy cơ "bắt dao rơi" đã thành hiện thực trên nền cũ:** `VN-Index` thủng đáy `1,571.11` ngày `28/12`, `FUEVFVND` giảm `-6.23%`/5 phiên (ước tính riêng `28/12` giảm `-2.92%`). Thực tế Supabase xác nhận **HPG đã thủng `19,350` và đóng cửa ở `17,800 VND` (`2026-12-28`, `-8.01%`/5 phiên)**, ép `RSI(14)` xuống **`22.86`** — thấp hơn `VAL 250D (21,983)` tới **`-19.03%`** và đang rơi trong `LVN` mỏng thanh khoản.
2. **Bẫy định giá chu kỳ (Cyclical P/E Trap):** Lịch sử `HPG` ghi nhận bội số rẻ nhất ngay đỉnh chu kỳ (`FY2021 P/E = 2.41x`, `EV/EBITDA = 2.63x`), sau đó LNST sụp `-75.4%` (`FY2022`) và `-19.4%` (`FY2023`). Nếu biên gộp `17.17%` co hẹp mạnh do HRC/thép Trung Quốc, `P/E` thực tế có thể nhảy vọt lên `12–15x`.
3. **Chất lượng lợi nhuận Q1/2026 & Áp lực đòn bẩy/Capex:** Biên ròng Q1/2026 đạt `17.00%` bất thường chưa có thuyết minh chi tiết; tổng nợ vay lập đỉnh **`105,736.7 tỷ`**, lãi vay TTM tăng gần gấp đôi lên **`5,863.6 tỷ`** (`ICR` giảm `6.56x` → `5.22x`), và `CIP` nhích ngược từ `10,721.1 tỷ` lên **`16,113.3 tỷ`**.
4. **Rủi ro cấu trúc danh mục:** Mua riêng HPG (100% cổ phiếu Core thực tế) làm mất đa dạng hóa của `CORE_DIAMOND10_HPG_EW`, gây **tracking error cực lớn** so với `FUEVFVND` và dồn 100% beta ngành thép.

### 4.2. Các điểm Đã được Giải tỏa qua Tranh luận Vòng 2 (`#10`, `#11`) & Đối chiếu Supabase

| Điểm chất vấn (`#9`) | Kết quả giải tỏa sau Vòng 2 & đối chiếu dữ liệu mới nhất |
| :--- | :--- |
| **Thời điểm giải ngân giữa `RISK_OFF`** | `market-analyst` (`#10`) **đồng thuận chuyển sang `CHỜ XÁC NHẬN`**, chứng minh chi phí cơ hội chờ 2–3 phiên chỉ `~0.12%–0.20%` NAV. |
| **Hiệu lực tín hiệu `Spring 12-09` (`19,350`)** | Sau khi vòng 2 hạ xuống `CHƯA XÁC NHẬN` (`#11`), dữ liệu Supabase **`2026-12-28` (`17,800 VND`) xác nhận nền `19,350` ĐÃ BỊ PHÁ VỠ.** |
| **Định giá nếu gọt đột biến Q1/2026** | Đưa biên ròng Q1 (`17.00%`) về `12.0%` → `EPS 2,937 VND`, **`P/E ex-MI = 6.06x`** (tại `17,800`) / `6.59x` (`19,350`). Về `13.0%` → `EPS 3,000 VND`, **`P/E ex-MI = 5.93x`** (`17,800`) / `6.45x` (`19,350`). **Định giá vẫn hấp dẫn.** |
| **Stress test biên LNG nén `11%–12%`** | Giữ sản lượng & DTT TTM (`216,450.4 tỷ`), chi phí ngoài giá vốn `3.05%` (`6,592.4 tỷ`), `D&A 11,651.3 tỷ`, lãi vay `5,863.6 tỷ`: Biên `11%` → `EBITDA 28,868.4 tỷ`, **`ICR = 2.94x`**, **`Net Debt/EBITDA = 2.06x`**. Biên `12%` → `EBITDA 31,032.9 tỷ`, **`ICR = 3.31x`**, **`Net Debt/EBITDA = 1.92x`**. **Vẫn trong ngưỡng chịu đựng nếu giữ sản lượng.** |
| **Ưu tiên mua riêng HPG vs cả rổ Core** | **Cả 3 agent đồng thuận** không nên mua HPG đơn lẻ làm 100% cổ phiếu Core; ưu tiên **đồng bộ cả 10 mã `CORE_DIAMOND10_HPG_EW`** khi mở khóa. |

### 4.3. Rủi ro Còn mở (Cần Chủ đầu tư Lưu ý)
1. **Dữ liệu phiên `2026-12-29` chưa chốt vào DB:** Supabase đã có đủ đến hết phiên **`2026-12-28`** (`updated_at 2026-12-29 01:24 UTC` ≈ `08:24 ICT`); phiên `2026-12-29` sẽ được đồng bộ vào sáng `2026-12-30` (`09:00 ICT`).
2. **Kịch bản kép suy thoái thép:** Stress test `#11` giữ nguyên sản lượng TTM; nếu **cả giá thép lẫn sản lượng** cùng giảm như FY2023, `ICR` có thể tụt xuống **`< 2.5x`**.
3. **Thuyết minh Q1/2026 & Capex mới:** Chưa kiểm chứng khoản mục lợi nhuận khác Q1/2026; cần theo dõi tốc độ giải ngân `CIP` (`16,113.3 tỷ`) và dư nợ vay (`105,736.7 tỷ`).
4. **Vùng xám quy chế `DOC-01` §2.1 vs §2.2:** Hiến chương cho phép *nắm giữ* `CORE` bất kể Regime (§2.2) nhưng nêu nguyên tắc chung *không mở mới trong `RISK_OFF`* (§2.1). Khởi tạo `CORE` từ `0%` cần Chủ đầu tư phê duyệt tường minh.

---

## 5. Checklist Tuân thủ Pre-Trade Gate (`SOP-04` & `DOC-01`)

| # | Điều kiện Kiểm tra | Trạng thái | Ghi chú & Khác biệt `CORE` vs `SATELLITE` |
| :---: | :--- | :---: | :--- |
| 1 | **Đúng Sleeve (`--sleeve core`) & tỷ lệ `40:60`** | **Cảnh báo** | Hiện `NAV = 0 VND` (`core = 0%`, `sat = 0%` → hệ thống báo `VI PHẠM / CẦN TÁI CÂN BẰNG`). Khi nạp tiền qua `fund cash-in` (không kèm `--sleeve`), hệ thống tự động chia `40% CORE / 60% SATELLITE`. |
| 2 | **Tỷ trọng HPG = `10% CORE` (`4.0%` Tổng Vốn), drift `±2.5%`** | **Cảnh báo** | Mua riêng lẻ HPG = 100% cổ phiếu Core thực tế (9 mã kia `0%`), **vượt xa biên lệch `±2.5%` nội bộ (`SOP-05`)**. Đạt chuẩn khi giải ngân đồng bộ cả rổ 10 mã. |
| 3 | **Quy mô lệnh chuẩn `3%–5%` Vốn tự có** | **Đạt / Lưu ý** | Tổng mục tiêu HPG `4.0%` Vốn tự có nằm trong chuẩn `3%–5%`. Nếu chia 2–3 nhịp (`1.3%–2.0%`/lệnh) thì thấp hơn ngưỡng chuẩn để quản trị rủi ro — cần ghi chú rõ lý do. |
| 4 | **`Margin = 0%` (bắt buộc trong `RISK_OFF`)** | **Đạt** | Toàn bộ 3 agent đều khóa `Margin = 0%` (`DOC-01` §2.2). |
| 5 | **Trần `10%`/mã & `RISK_OFF` bank = `0%`** | **N/A (Core)** | Theo `DOC-01` §2.3 & `SOP-02`, các giới hạn này **chỉ áp dụng cho `SATELLITE`**, không áp dụng cho `CORE` (`CORE` giữ nguyên 5 mã ngân hàng `TCB, MBB, VPB, HDB, ACB`). |
| 6 | **`Market Regime` cho phép mở mới (`RISK_OFF`)** | **Cảnh báo đỏ** | Đang `RISK_OFF` (`DistributionDays = 7`, `Breadth = 9.0%`). Khởi tạo **mới từ `0%`** cần phê duyệt ngoại lệ tường minh của Chủ đầu tư (ưu tiên mặc định §2.1 là chờ ổn định). |
| 7 | **Stop-loss / Target / `Reward:Risk >= 2:1`** | **Cảnh báo** | **`SATELLITE`:** bắt buộc cắt lỗ cứng `-7%` đến `-8%`. **`CORE`:** nắm giữ dài hạn, không cắt lỗ tự động. Tại **`17,800 VND` (`2026-12-28`)**, HPG đang trong `LVN 500D` (`15,845–18,886`), `ATR(14) = 475 VND (2.67%)`; nếu quy chiếu lên `MA200 = 22,191` (`+24.67%`) so với biên rủi ro `-7%/-8%` (`16,376–16,554`) thì `R:R ≈ 3.1–3.5:1` *(điều kiện tiên quyết là phải xác nhận dừng rơi)*. |
| 8 | **Dữ liệu giá & `RPT-Q01` cập nhật mới nhất** | **Đạt (đến `28/12`)** | Đã cập nhật trực tiếp từ Supabase (`market_prices_daily` đến **`2026-12-28`**, `updated_at 2026-12-29 08:24 ICT`) và tính đủ `Volume Profile` 4 khung. Riêng phiên `2026-12-29` chưa có trên DB (đồng bộ `09:00 ICT` ngày `30/12`). |

---

## 6. Phương án Thực thi & Quản trị Rủi ro

### 6.1. So sánh 3 Kịch bản Trình Chủ đầu tư

| Tiêu chí | **Phương án A** — HPG đơn lẻ chia nhịp (`CORE` ngoại lệ) | **Phương án B** — Đồng bộ cả rổ 10 mã `CORE` *(Ưu tiên khi mở khóa)* | **Phương án C** — Đứng ngoài chờ đủ 3 điều kiện *(Khuyến nghị ngay lúc này)* |
| :--- | :--- | :--- | :--- |
| **Thời điểm** | Sau khi kiểm tra thêm giá phiên `29/12` *(đã có đủ đến `28/12`)* | Sau khi thỏa đủ 3 điều kiện mở khóa | **Áp dụng ngay (`2026-12-29`)** |
| **Phạm vi giải ngân** | Chỉ `HPG` (`4.0%` Tổng Vốn tự có, chia 2–3 nhịp) | `10 mã CORE_DIAMOND10_HPG_EW` (`40%` Tổng Vốn, **`4.0%`/mã**) | `0%` (giữ `100%` tiền mặt) |
| **Rổ cổ phiếu** | `HPG` | `MWG, GMD, FPT, TCB, MBB, VPB, HDB, REE, ACB, HPG` | Chưa giải ngân |
| **Tuân thủ `SOP-05` (`±2.5%`)** | **Cần ngoại lệ** (lệch nội bộ lớn) | **Đạt chuẩn 100%** | N/A |
| **Tracking Error vs `FUEVFVND`** | Rất cao (100% beta thép) | Thấp (đa ngành, sát thiết kế rổ) | N/A (phòng thủ tiền mặt) |
| **Rủi ro drawdown ngắn hạn** | Cao nếu mua khi chưa có `Stopping Volume` | Trung bình (phân tán 10 mã) | **Thấp nhất** (`0%` rủi ro thị trường) |
| **Chi phí cơ hội** | Thấp | Thấp | `~0.12%–0.20%` NAV (nếu HPG bật `+3%–5%` trong 2–3 phiên) |
| **Margin / `SATELLITE`** | `0%` / `100%` tiền mặt | `0%` / `100%` tiền mặt | `0%` / `100%` tiền mặt |

### 6.2. Công thức Tính Khối lượng Cổ phiếu & Mốc Kỹ thuật Tham chiếu (HPG)

**Công thức chuẩn** (với `V` là Tổng Vốn tự có nạp vào quỹ, đơn vị VND; giá tham chiếu kiểm tra `P`):
- **Ngân sách `CORE` (`40%`):** `V_core = 0.40 × V`
- **Ngân sách mục tiêu cho `HPG` (`10%` của `CORE` = `4.0%` Tổng Vốn):** `V_HPG = 0.10 × V_core = 0.04 × V`
- **Số lượng cổ phiếu `HPG` làm tròn lô chẵn HOSE (100 CP):**
  $$\text{Quantity}_{\text{HPG}} = \left\lfloor \frac{0.04 \times V}{P \times 100} \right\rfloor \times 100$$

*Bảng minh họa (tính theo giá đóng cửa mới nhất trên Supabase **`P = 17,800 VND` ngày `2026-12-28`**):*

| Tổng Vốn tự có nạp (`V`) | Vốn `CORE` (`40%`) | Phân bổ `HPG` (`4.0%`) | Tổng CP `HPG` ước tính | Gợi ý chia 2 nhịp (`50% / 50%`) |
| ---: | ---: | ---: | ---: | :--- |
| `100,000,000 VND` | `40,000,000` | `4,000,000` | **`200 CP`** | `100 CP` / `100 CP` |
| `500,000,000 VND` | `200,000,000` | `20,000,000` | **`1,100 CP`** | `500 CP` / `600 CP` |
| `1,000,000,000 VND` | `400,000,000` | `40,000,000` | **`2,200 CP`** | `1,100 CP` / `1,100 CP` |

- **Các mốc giá chiến lược (cập nhật theo dữ liệu Supabase `2026-12-28`):**
  - Vùng giá hiện tại (trong `LVN`): **`17,800 VND`** (`RSI 22.86`, đáy 52W mới; **đã phá vỡ nền cũ `19,350`**)
  - Vùng kháng cự ngắn / `VAL 60D–120D`: **`19,768 – 21,244 VND`** (`VAL 60D = 19,768`, `POC 60D = 19,973`, `MA50 = 20,331`, `POC 120D = 21,104`)
  - Mục tiêu trung hạn 1: **`22,191 VND`** (`MA200`, `+24.67%` vs `17,800`)
  - Mục tiêu trung hạn 2: **`23,915 – 26,340 VND`** (`POC 500D = 23,915` / `POC 250D = 24,161` / `VAH 250D = 26,340`, `+34.4%` đến `+48.0%`)
  - Ngưỡng cảnh báo kỹ thuật: Biên dưới `LVN 500D` (`15,845 – 18,886 VND`); `ATR(14) = 475 VND (2.67%)` *(lưu ý không phải lệnh cắt lỗ tự động cho `CORE`)*.

---

## 7. Khung Phê duyệt của Chủ đầu tư (Human-in-the-Loop Approval Box)

*Chủ đầu tư (Fund Principal) đánh dấu `[x]` vào phương án lựa chọn và xác nhận các điều kiện đi kèm:*

- [x] **Phê duyệt Phương án C (Khuyến nghị của Hội đồng):** **TẠM DỪNG — CHỜ XÁC NHẬN** cho đến khi hoàn tất đủ 3 điều kiện mở khóa (kiểm tra thêm giá phiên `29/12`, ổn định `VN-Index` / `FUEVFVND`, xác nhận HPG dừng rơi và tạo nền mới).
- [ ] **Phê duyệt Phương án B (Ưu tiên khi mở khóa):** Giải ngân đồng bộ cả rổ **10 mã `CORE_DIAMOND10_HPG_EW`** (`40%` Vốn tự có, mỗi mã `4.0%`, `Margin = 0%`).
- [ ] **Phê duyệt Phương án A (Ngoại lệ `SOP-05` & `DOC-01` §2.1):** Cho phép giải ngân thí điểm riêng **HPG `4.0%` Tổng Vốn tự có** chia 2–3 nhịp dưới `--sleeve core`, chấp nhận lệch chuẩn nội bộ tạm thời cho tới kỳ tái cân bằng 4 tuần.
- [x] **Xác nhận kỷ luật đi kèm:** Giữ `SATELLITE = 100%` tiền mặt và **`Margin = 0%`** trong suốt thời gian `Market Regime = RISK_OFF`.

| Hạng mục | Thông tin |
| :--- | :--- |
| **Chữ ký / Phê duyệt Chủ đầu tư** | **Đã phê duyệt — Chủ đầu tư (Fund Principal)** |
| **Ngày phê duyệt** | **`29 / 12 / 2026`** |
| **Ghi chú chỉ đạo bổ sung** | Chủ đầu tư xác nhận **Phương án C**: không tham gia đầu tư vào HPG tại thời điểm hiện tại, giữ tiền mặt và chờ xác nhận đủ điều kiện mở khóa. |

---

## 8. Nhật ký Hội đồng Swarm

| Thứ tự | Agent | Vai trò | Tham chiếu `#seq` | Đóng góp chính |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `market-analyst` | Agent 1 — Market Regime Analyst | `#1`, `#7`, `#10` | Đánh giá `RISK_OFF`, diễn biến `21/12–28/12`, đà rơi `FUEVFVND` (`-6.23%`); vòng 2 đồng thuận chuyển sang **`CHỜ XÁC NHẬN`**. |
| 2 | `hpg-analyst` | Agent 2 — Stock & Thesis Analyst | `#2`, `#8`, `#11` | Phân tích cơ bản `ex-MI`, định giá, cổ tức, đồng thuận 74 quỹ, VP 4 khung, kiểm toán 6 lỗi/độ trễ `HPG.md`; vòng 2 hạ `Spring 12-09`, tính `P/E` chuẩn hóa & stress test biên LNG `11%–12%`. |
| 3 | `risk-critic` | Agent 3 — PM / Risk / Devil's Advocate | `#3`, `#9`, `#12` | Kiểm toán Pre-Trade Gate (`SOP-04`), nêu Bear Case (bắt dao rơi, bẫy chu kỳ, nợ vay/CIP, độ trễ dữ liệu), chất vấn vòng 2 và chốt bàn giao kết luận thống nhất. |
| 4 | `memo-writer` | Agent 4 — Decision Memo Synthesizer | `#4` | Tổng hợp toàn bộ `#7–#12` thành Decision Memo hoàn chỉnh trình Chủ đầu tư (tại file này). |
| 5 | `verifier` | Kiểm chứng Độc lập | `#5`, `#14` | Đã kiểm chứng đạt chuẩn bản dự thảo hội đồng (`#14`); bản sửa đổi cuối đã đối chiếu lại trực tiếp với Supabase (`market_prices_daily` đến `2026-12-28`) và 4 góp ý của Chủ đầu tư. |
