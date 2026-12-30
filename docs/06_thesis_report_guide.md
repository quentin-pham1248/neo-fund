# Hướng dẫn Trình bày Báo cáo Phân tích Doanh nghiệp (`RPT-Q01`)

> **Phạm vi áp dụng:** Tất cả báo cáo luận điểm đầu tư lưu tại `reports/theses/<SYMBOL>.md`.
> **Mục tiêu:** Đảm bảo tính nhất quán cấu trúc, độ chính xác dữ liệu (`ex-MI`, giá đã điều chỉnh), và chiều sâu phân tích định lượng + kỹ thuật giữa mọi loại hình doanh nghiệp trong hệ thống `neo-fund`.
> **Ngày ban hành:** `2026-12-29`

---

## 1. Cấu trúc Khung Bắt buộc (Dùng chung cho mọi loại hình)

Mọi báo cáo `reports/theses/<SYMBOL>.md` tuân theo **5 phần cố định** + khối Metadata đầu trang:

```text
# Báo cáo Phân tích Doanh nghiệp (RPT-Q01) — <SYMBOL>
> Metadata (Mã, Tên, Phân loại, Nhóm danh mục neo-fund, Lưu ý quy chế, Kỳ dữ liệu cơ bản, Kỳ dữ liệu giá, Ngày lập/cập nhật)

## 1. Tóm tắt Điều hành (Executive Summary)
## 2. Phân tích Cơ bản (theo loại hình doanh nghiệp)
   ### 2.1. Quy mô & Tăng trưởng (FY2021–FY2025 & Q4/2025–Q3/2026 + TTM)
   ### 2.2. Hiệu quả Sinh lời, Biên lợi nhuận & Vận hành đặc thù
   ### 2.3. Chất lượng Tài sản / Sức khỏe Tài chính & Dòng tiền
   ### 2.4. Định giá (ex-MI), Chính sách Cổ tức & Đồng thuận Quỹ tổ chức
## 3. Phân tích Kỹ thuật & Volume Profile
   ### 3.1. Xu hướng, Động lượng, Thanh khoản & Sức mạnh Tương đối
   ### 3.2. Bản đồ Volume Profile (60D / 120D / 250D / 500D)
   ### 3.3. Hành động giá & VSA 10 phiên gần nhất
   ### 3.4. Bản đồ Vùng giá Chiến lược
## 4. Rủi ro & Đề xuất Vận hành cho `neo-fund`
## 5. Nhật ký Rà soát Hàng quý (Quarterly Review Log)
```

### Quy ước bắt buộc toàn hệ thống
1. **Loại trừ lợi ích cổ đông thiểu số (`ex-MI`):**
   - `EPS_TTM (ex-MI) = SUM_4Q(isa22) / shares` → `P/E (ex-MI) = Giá / EPS_TTM (ex-MI)`
   - `BVPS (ex-MI) = (bsa78 - bsa210) / shares` → `P/B (ex-MI) = Giá / BVPS (ex-MI)`
   - Luôn nêu rõ tỷ trọng `bsa210 / bsa78` và `isa21 / isa20` để đánh giá mức độ pha loãng lợi ích CĐTS.
2. **Đơn vị & định dạng:** Tiền tệ **`tỷ VND`** (1 chữ số thập phân); giá CP / `EPS` / `BVPS` **`VND`**; tỷ lệ **`%`** (2 chữ số thập phân); bội số **`x`** (2 chữ số thập phân).
3. **Bắt buộc có nhận xét phân tích phía dưới mỗi bảng số liệu** — không liệt kê số liệu đơn thuần.
4. **Dữ liệu kiểm chứng Supabase:** Ghi rõ kỳ dữ liệu và bảng nguồn (`financial_fundamentals`, `market_prices_daily`, `corporate_events`, `analytics.v_fund_consensus_holdings`, `analytics.v_stock_profiles_latest`, `public.watchlist`).
5. **Đồng bộ `public.watchlist`:** Trạng thái ở Metadata và Mục 5 phải khớp với `public.watchlist.group_type` (`CORE` / `BANK` / `SATELLITE`), `is_active` và `market_tickers.is_watchlist`.

---

## 2. Yêu cầu Phân tích Cơ bản (`Mục 2`) theo Loại hình Doanh nghiệp

### 2.1. Doanh nghiệp Phi tài chính (`NON_FINANCIAL`)
*Báo cáo mẫu chuẩn:* `IDC.md`, `BMP.md`, `SIP.md`, `HPG.md`, `MWG.md`, `REE.md`, `FPT.md`, `GMD.md`.

| Tiểu mục | Chỉ tiêu bắt buộc trong bảng | Yêu cầu phân tích phía dưới bảng |
| :--- | :--- | :--- |
| **2.1. Quy mô & Tăng trưởng** | `Doanh thu thuần (isa3)`, `Lợi nhuận gộp (isa5)`, `EBIT`, `EBITDA`, `Chi phí lãi vay (isa8)`, `LNST hợp nhất (isa20)`, `Lợi ích CĐTS (isa21)`, `LNST CĐ mẹ (isa22)` (`FY2021–FY2025` + 4 quý gần nhất + `TTM`) | CAGR giai đoạn 5 năm; động lực tăng/giảm doanh thu & lợi nhuận 9T gần nhất; lưu ý mùa vụ hoặc lợi nhuận bất thường; ghi chú `ebit/ebitda` quý của Vietcap là `RATIO_TTM`. |
| **2.2. Hiệu quả & Vốn lưu động** | `Biên LNG`, `Biên EBIT`, `Biên ròng`, `ROE`, `ROA`, `ROIC`, **`DSO`**, **`DIO`**, **`DPO`**, **`CCC = DSO + DIO - DPO`** | Đánh giá xu hướng mở rộng/thu hẹp biên lợi nhuận; năng lực định giá/chi phí đầu vào; giải thích các biến động đột biến ở `DIO` / `DSO` / `CCC` (ví dụ kết chuyển tồn kho BĐS KCN). |
| **2.3. Tài chính, Dòng tiền & Capex** | `Tổng tài sản (bsa53)`, `VCSH (bsa78)`, `MI (bsa210)`, `Tiền + ĐTNH (bsa2+bsa5)`, `Tổng nợ vay (bsa56+bsa71)`, **`Net Debt`**, `Net Debt / EBITDA`, **`CIP (bsa188)`**, `D/E`, `Vay có lãi / VCSH`, `Current / Quick Ratio`, **`CFO (cfa18)`**, **`Capex (cfa19)`**, **`FCF = CFO + Capex`**, **`ICR = EBIT / |Lãi vay|`** | Xác định vị thế tiền ròng/nợ ròng; tỷ lệ `CFO / LNST`; đánh giá chu kỳ đầu tư `Capex` qua `CIP`; lưu ý đặc thù kế toán (ví dụ doanh thu chưa thực hiện ở KCN). |
| **2.4. Định giá, Cổ tức & Quỹ** | `P/E (ex-MI)`, `P/B (ex-MI)`, `EV/EBITDA` (cả Vietcap & tự tính bỏ tiền ròng); bảng lịch sử **`FY2021–FY2025` + `TB 5 năm`**; bảng **`corporate_events`** (tiền mặt, CP thưởng, ESOP); **`v_fund_consensus_holdings`** | So sánh chiết khấu/thặng dư so với TB 5 năm; tính **tỷ suất cổ tức tiền mặt (%)** tại giá hiện tại; nêu tác động kỹ thuật của GDKHQ đến `MA` / `VP`; nhận xét mức độ đồng thuận tổ chức. |

---

### 2.2. Ngân hàng (`FINANCIAL — BANK`)
*Báo cáo mẫu chuẩn:* `MBB.md`, `ACB.md`, `CTG.md`, `HDB.md`, `TCB.md`, `VPB.md`.
*Lưu ý phương pháp:* **Không áp dụng** `D/E`, `EV/EBITDA`, `DSO/DIO/DPO/CCC`, `FCF` cho ngân hàng.

| Tiểu mục | Chỉ tiêu bắt buộc trong bảng | Yêu cầu phân tích phía dưới bảng |
| :--- | :--- | :--- |
| **2.1. Quy mô Thu nhập & Tăng trưởng** | `Thu nhập lãi thuần (NII)`, `Lãi thuần dịch vụ`, `TOI`, `OPEX`, `PPOP`, `Chi phí dự phòng`, `LNTT`, `LNST CĐ mẹ` (`FY2021–FY2025` + các quý năm hiện tại + `TTM`) | Tăng trưởng `NII`/`TOI`/`PPOP`; tách biệt tăng trưởng lợi nhuận **lõi (`PPOP`)** và tác động từ **trích lập dự phòng**; tiến độ hoàn thành kế hoạch năm (nếu có). |
| **2.2. Sinh lời, NIM, CASA & CIR** | **`NIM`**, `Lợi suất TS sinh lãi (Yield)`, `Chi phí vốn (COF)`, **`CASA`**, **`CIR`**, `nonII` (nếu có), **`ROE`**, **`ROA`** (`FY2021–Q3 gần nhất`) | Xác định `NIM` đang mở rộng hay bị nén (so sánh tốc độ đổi của `Yield` vs `COF`); đánh giá lợi thế `CASA` và hiệu quả số hóa qua `CIR`; hiển thị giá trị tuyệt đối cho `COF`/`CIR`. |
| **2.3. Chất lượng Tài sản & An toàn Vốn** | `Tổng tài sản`, `VCSH hợp nhất`, `MI`, `VCSH CĐ mẹ`, `Dư nợ cho vay`, `Tiền gửi KH`, `Tăng trưởng tín dụng/tiền gửi`, **`LDR`**, **`NPL`**, `Nợ nhóm 2` (nếu có), **`LLR`**, `Credit Cost`, **`CAR`** (kỳ năm) | Đối chiếu tốc độ tăng tín dụng vs huy động; đánh giá độ dày bộ đệm `LLR` và `CAR` (đặc biệt watch-item khi `CAR` mỏng hoặc `LDR` cao). |
| **2.4. Định giá (`P/B` vs `ROE`), Cổ tức & Quỹ** | `P/B (ex-MI)`, `P/E (ex-MI)` so với **lịch sử 5 năm (`TB 5 năm`)** và **peers cùng ngành** (`VCB`, `BID`, `CTG`, `MBB`, `TCB`, `ACB`, `VPB`, `HDB`); bảng `corporate_events` (tiền mặt, CP, quyền mua, riêng lẻ); đồng thuận quỹ + top 10 quỹ | Phân tích mối quan hệ **`P/B` vs `ROE`** để xác định Risk/Reward; giải thích nhu cầu tăng vốn/chia cổ tức CP gắn với `CAR`. |

---

### 2.3. Công ty Chứng khoán (`FINANCIAL — SECURITIES`)
*Báo cáo mẫu chuẩn:* `SSI.md`.
*Lưu ý phương pháp:* Không áp dụng `DSO/DIO/DPO` hay `FCF` công nghiệp; tập trung vào **cơ cấu doanh thu theo chu kỳ**, **dư địa Margin**, và **quy mô danh mục `FVTPL`**.

| Tiểu mục | Chỉ tiêu bắt buộc trong bảng | Yêu cầu phân tích phía dưới bảng |
| :--- | :--- | :--- |
| **2.1. Quy mô & Cơ cấu Doanh thu** | `Tổng doanh thu HĐ (isa3)`, `Lãi FVTPL (iss115)`, `Lỗ FVTPL (iss124)`, `Lãi ròng FVTPL`, **`Lãi cho vay margin (iss120)`**, **`Doanh thu môi giới (iss42)`**, `Chi phí HĐ (isa4)`, `LN gộp (isa5)`, **`Chi phí tài chính (iss146)`**, `LNTT`, `MI`, `LNST CĐ mẹ` | Tách rõ đóng góp của 3 trụ cột (**Tự doanh/FVTPL**, **Margin**, **Môi giới**); đánh giá độ bền của lãi margin so với tính chu kỳ của môi giới; theo dõi `spread` cho vay qua chi phí tài chính. |
| **2.2. Hiệu quả Sinh lời & Biên LN** | `Biên LNG`, `Biên EBIT`, `Biên ròng`, **`ROE`**, **`ROA`**, **`ROIC`** (`FY2021–quý gần nhất`) | Phân biệt `ROE` giảm do lợi nhuận suy yếu hay do **"hiệu ứng mẫu số" tăng vốn**; đối chiếu `ROIC` để kiểm chứng hiệu quả sử dụng vốn lõi. |
| **2.3. Chất lượng Tài sản & Đòn bẩy** | `Tổng tài sản`, `Tiền mặt (bsa2)`, **`Tài sản FVTPL (bsa6)`**, **`Dư nợ Margin (bss215)`**, `Vay nợ ngắn hạn (bsa56)`, `VCSH`, `MI`, **`Margin / VCSH`** (so trần 200%), **`FVTPL / VCSH`**, `FVTPL / Tổng TS`, `D/E`, **`Vay có lãi / VCSH`**, `Current Ratio` | Tính dư địa cho vay margin còn lại so với **trần pháp lý `200%` VCSH**; đánh giá rủi ro tập trung & rủi ro lãi suất trên danh mục `FVTPL`. |
| **2.4. Định giá (`ex-MI`), Cổ tức & Quỹ** | `P/E (ex-MI)`, `P/B (ex-MI)` so với **lịch sử 5 năm**; bảng `corporate_events` (tiền mặt, CP thưởng, quyền mua, ESOP, riêng lẻ); bảng top 10 quỹ (`v_fund_consensus_holdings`) | Tính tỷ suất cổ tức tiền mặt; đo lường mức pha loãng số CP 5 năm; đánh giá mức độ nhạy cảm với dòng vốn **ETF ngoại** và câu chuyện nâng hạng. |

---

## 3. Yêu cầu Phân tích Kỹ thuật & Volume Profile (`Mục 3` — Dùng chung)

| Tiểu mục | Dữ liệu bắt buộc | Yêu cầu diễn giải |
| :--- | :--- | :--- |
| **3.1. Xu hướng, Động lượng & Sức mạnh Tương đối** | Giá đóng cửa; **`MA20/MA50/MA100/MA200`** (giá điều chỉnh); Đỉnh/Đáy 52W & drawdown; **`RSI(14)`**; **`ATR(14)`**; lợi suất **`1W/1M/3M/6M/YTD/1Y/3Y`** đối chiếu **`VNINDEX`**; **`ADTV 20D`** (lưu ý chuẩn thanh khoản 10–20 tỷ/phiên); **Khối ngoại ròng `20D/60D/1Y`**; **Chân dung Hành vi Pure P&V** (`analytics.v_stock_profiles_latest`: `Cluster`, `Vol Tag`, `Shift`) | Đánh giá vị thế xu hướng so với các đường MA; xác định quá mua/quá bán và biến động tương đối so với VNINDEX; nhận xét sự đảo chiều/bền bỉ của dòng tiền ngoại. Với **Chân dung Hành vi Pure P&V**, ưu tiên **phân tích định tính ý nghĩa hành vi** (cấu trúc dòng tiền, độ sâu sổ lệnh, tính cách biến động, trạng thái `Shift`, hàm ý thực thi) thay vì liệt kê số liệu kỹ thuật khô khan. |
| **3.2. Bản đồ Volume Profile** | Tính trực tiếp từ `market_prices_daily` (giá đã điều chỉnh) bằng **`VolumeProfileCalculator` (`src/fund/agents/analyzer.py`)** theo chuẩn thống nhất toàn hệ thống: **`50 mức giá (50 bins), Value Area 70%`**. Bắt buộc đủ **4 khung**: **`60D`**, **`120D`**, **`250D (1Y)`**, **`500D (2Y)`**, gồm đầy đủ **`VAL / POC / VAH / HVN / LVN`** (mẫu bảng: `Khung \| VAL \| POC \| VAH \| Cụm HVN chính (% KL) \| Cụm LVN chính (% KL) \| Ý nghĩa cung–cầu`) | Bắt buộc có nhận xét phân tích phía dưới bảng: đánh giá **vị thế giá so với vùng giá trị `VAL–VAH`**, nhận diện **vùng thanh khoản mỏng `LVN`** (vùng dễ trượt giá / ít kháng cự), và **cụm thanh khoản dày `HVN`** (hỗ trợ / kháng cự cung kẹp lõi và dài hạn 2Y). Ghi rõ `as_of_date` khi chạy tính toán. |
| **3.3. Hành động giá & VSA 10 phiên** | Bảng OHLCV + `KL` + `GTGD (tỷ)` + **`Ngoại ròng (tỷ)`** cho 10 phiên gần nhất, dùng **dữ liệu khớp lệnh & khối ngoại ròng chuẩn hóa từ Vietcap IQ trên Supabase (đơn vị VND gốc**, quy đổi `÷ 1e9` sang `tỷ VND` — gồm `total_match_value` / `value` và `foreign_net_value_total`; *bổ sung `Active Flow` nếu có nguồn AlgolabX*) | Phân tích cấu trúc nến–khối lượng (tích lũy cạn cung, rút chân, gãy nền, `Selling Climax`...) kèm **phân tích dòng tiền khối ngoại** trong 10 phiên (tổng mua/bán ròng 10 phiên, phiên gom/xả nổi bật, mức độ hấp thụ cung và vai trò dẫn dắt giá). |
| **3.4. Bản đồ Vùng giá Chiến lược** | 4 mốc định lượng cụ thể: (1) **Hỗ trợ / Gom**, (2) **Kháng cự ngắn / Điểm kích hoạt**, (3) **Mục tiêu trung hạn**, (4) **Ngưỡng cảnh báo kỹ thuật (Invalidate nền)** | Mỗi mốc phải gắn với căn cứ kỹ thuật cụ thể (`VAL`, `POC`, `VAH`, `HVN`, `LVN`, `MA`, đáy/đỉnh 52W) và điều kiện khối lượng xác nhận. |

---

## 4. Mục 4 & Mục 5 (Dùng chung)
- **Mục 4 (Rủi ro & Đề xuất Vận hành cho `neo-fund`):** Tối thiểu 3 rủi ro trọng yếu định lượng được + đề xuất vị thế rõ ràng gắn với sleeve (`CORE` / `BANK` / `SATELLITE` / `WATCHLIST`) và điều kiện giải ngân / theo dõi.
- **Mục 5 (Nhật ký Rà soát Hàng quý):** Bảng theo dõi các kỳ BCTC (`Kỳ BCTC | Ngày cập nhật | Fair Value / Định giá tham chiếu | Trạng thái | Ghi chú`).
