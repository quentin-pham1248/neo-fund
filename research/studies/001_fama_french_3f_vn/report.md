# Báo cáo Nghiên cứu Định lượng: Kiểm định Mô hình Fama-French 3 Nhân tố tại Thị trường Việt Nam (01/2021 – 11/2026)

- **Mã nghiên cứu:** `001_fama_french_3f_vn`
- **Ngày hoàn thành:** 2026-12-17
- **Tác giả:** neo-fund Research

---

## Tóm tắt điều hành (Executive Summary)
Nghiên cứu kiểm định mô hình Fama-French 3 nhân tố ($R_m - R_f$, $SMB$, $HML$) trên rổ **69 cổ phiếu phi tài chính** (đã loại trừ 33 mã Ngân hàng, Chứng khoán, Bảo hiểm, Tài chính và ETF) tại thị trường Việt Nam từ dữ liệu Supabase giai đoạn `2021-01` đến `2026-11`. Áp dụng tái cân bằng theo quý và **độ trễ công bố BCTC 3 tháng (3-month lag)** để loại bỏ triệt để *look-ahead bias*, mẫu kiểm định hiệu lực đạt **$T = 65$ tháng** (`2021-07` → `2026-11`).

Kết quả thực nghiệm cho thấy mô hình 3 nhân tố giải thích rất tốt sự biến thiên lợi suất chuỗi thời gian của 6 danh mục test với **Adjusted $R^2$ từ $72.94\%$ đến $88.77\%$**, đồng thời **không bác bỏ giả thuyết GRS** ($F = 0.7734$, $p = 0.5941$) — tức là không tồn tại Alpha dư đồng thời có ý nghĩa thống kê. Tuy nhiên, phần bù trung bình của $SMB$ ($+4.54\%/\text{năm}$, $p = 0.5585$) và $HML$ ($+7.65\%/\text{năm}$, $p = 0.4993$) tuy dương nhưng chưa đạt ý nghĩa thống kê ở mức $\alpha = 0.05$ do biến động cao trong giai đoạn 2021–2026.

---

## 1. Câu hỏi Nghiên cứu & Giả thuyết

### 1.1. Câu hỏi nghiên cứu
- **RQ1:** Ba nhân tố $R_m - R_f$, $SMB$, $HML$ có giải thích được biến thiên lợi suất của các danh mục cổ phiếu phi tài chính tại Việt Nam giai đoạn 2021–2026 không?
- **RQ2:** Phần bù quy mô ($SMB$) và giá trị ($HML$) có khác $0$ có ý nghĩa thống kê ($\alpha = 0.05$) không?
- **RQ3:** Các danh mục test phân theo Size × B/M có tạo ra Jensen's Alpha khác $0$ đồng thời sau khi kiểm soát 3 nhân tố không?

### 1.2. Giả thuyết kiểm định
- **$H_{0,1}$:** $\mathbb{E}[SMB] = 0$ và $\mathbb{E}[HML] = 0$.
- **$H_{0,2}$:** $\alpha_1 = \alpha_2 = \dots = \alpha_6 = 0$ (kiểm định đồng thời GRS).

---

## 2. Dữ liệu & Phương pháp Định lượng

### 2.1. Nguồn dữ liệu & Xử lý mẫu (Supabase Read-Only)
- **Bảng dữ liệu:** `public.market_tickers`, `public.market_prices_daily`, `public.financial_fundamentals` (`period_type = 'Q'`).
- **Rổ cổ phiếu:** Từ 102 mã phi benchmark, loại trừ **33 mã** gồm 18 mã Ngân hàng, 13 mã Chứng khoán & Tài chính (`BSI, CTS, DSE, EVF, FTS, HCM, SSI, TCX, VCI, VCK, VIX, VND, VPX`), 1 mã Bảo hiểm (`BVH`) và 1 mã ETF (`FUEVFVND`), còn lại **69 mã phi tài chính**.
- **Chống Look-ahead Bias (3-month lag):** Dữ liệu `total_equity` của quý $Q$ kết thúc tại $T_Q$ chỉ được đưa vào tính tỷ số $BE/ME$ ở kỳ tái cân bằng $T \ge T_Q + 3\text{ tháng}$. Vì `financial_fundamentals` trong hệ thống bắt đầu từ Q1/2021 (`2021-03-31`), kỳ tái cân bằng đầu tiên có dữ liệu BCTC hợp lệ là `2021-06-30`, dẫn đến chuỗi lợi suất danh mục bắt đầu từ **`2021-07`** đến **`2026-11`** ($T = 65$ tháng).
- **Lãi suất phi rủi ro ($R_f$):** $4.5\%/\text{năm}$ ($\approx 0.3675\%/\text{tháng}$); kiểm tra độ nhạy ở $3.5\%$ và $5.5\%$.

### 2.2. Mô hình định lượng
- **Tái cân bằng:** Theo quý (cuối tháng 3, 6, 9, 12), phân chia 2×3 theo trung vị vốn hóa (`S`, `B`) và phân vị 30%–40%–30% của $BE/ME$ (`L`, `M`, `H`), tính lợi suất theo **Value-Weighted** dùng vốn hóa tháng liền trước ($ME_{t-1}$).
- **Hồi quy chuỗi thời gian (Newey-West HAC, `maxlags=3`):**
  $$R_{i,t} - R_{f,t} = \alpha_i + \beta_i (R_{m,t} - R_{f,t}) + s_i SMB_t + h_i HML_t + \varepsilon_{i,t}$$

---

## 3. Kết quả Tính toán Thực nghiệm

### 3.1. Thống kê mô tả các nhân tố (Theo tháng, $T = 65$)
| Nhân tố | Trung bình (%/tháng) | Quy đổi năm (%/năm) | Độ lệch chuẩn (%/tháng) | $t$-stat | $p$-value |
|---|---:|---:|---:|---:|---:|
| $R_m - R_f$ (`VNINDEX`) | $+0.029\%$ | $+0.35\%$ | $5.516\%$ | $0.043$ | $0.9659$ |
| $SMB$ (Small − Big) | $+0.379\%$ | $+4.54\%$ | $5.190\%$ | $0.588$ | $0.5585$ |
| $HML$ (High − Low B/M) | $+0.638\%$ | $+7.65\%$ | $7.569\%$ | $0.679$ | $0.4993$ |

**Ma trận tương quan:**
- $\text{Corr}(R_m - R_f, SMB) = -0.2169$
- $\text{Corr}(R_m - R_f, HML) = +0.3543$
- $\text{Corr}(SMB, HML) = +0.0751$

*(Mức tương quan thấp giữa các nhân tố cho thấy không có hiện tượng đa cộng tuyến nghiêm trọng.)*

### 3.2. Kết quả Hồi quy OLS (Newey-West HAC) trên 6 Danh mục Test
| Danh mục | $\alpha$ (%/tháng) | $t(\alpha)$ | $p(\alpha)$ | $\beta_{Mkt}$ | $t(Mkt)$ | $\beta_{SMB}$ | $t(SMB)$ | $\beta_{HML}$ | $t(HML)$ | Adj. $R^2$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **SL** | $0.42\%$ | $1.01$ | $0.3110$ | $0.9975$ | $11.74$ | $+0.7607$ | $6.50$ | $-0.3129$ | $-4.30$ | **$73.65\%$** |
| **SM** | $0.83\%$ | $1.74$ | $0.0812$ | $0.8631$ | $11.02$ | $+0.7941$ | $14.00$ | $+0.2375$ | $5.01$ | **$77.63\%$** |
| **SH** | $0.36\%$ | $0.94$ | $0.3453$ | $1.2155$ | $16.56$ | $+0.7406$ | $8.53$ | $+0.4973$ | $7.80$ | **$88.77\%$** |
| **BL** | $0.68\%$ | $1.59$ | $0.1126$ | $1.0615$ | $13.43$ | $-0.2745$ | $-2.34$ | $-0.4457$ | $-5.66$ | **$72.94\%$** |
| **BM** | $0.19\%$ | $0.65$ | $0.5145$ | $1.1711$ | $14.50$ | $-0.1757$ | $-1.65$ | $+0.1234$ | $2.17$ | **$80.72\%$** |
| **BH** | $0.75\%$ | $1.57$ | $0.1165$ | $0.8435$ | $8.47$ | $-0.2544$ | $-1.88$ | $+0.7441$ | $7.86$ | **$85.31\%$** |

- **Kiểm định đồng thời GRS F-test:** $F = 0.7734$, **$p\text{-value} = 0.5941$** ($> 0.05$).
- **Phân tích độ nhạy theo $R_f$:**
  - $R_f = 3.5\%/\text{năm}$: GRS $F = 0.7527$ ($p = 0.6099$)
  - $R_f = 4.5\%/\text{năm}$: GRS $F = 0.7734$ ($p = 0.5941$)
  - $R_f = 5.5\%/\text{năm}$: GRS $F = 0.5750$ ($p = 0.7485$)

### 3.3. Biểu đồ minh họa
- [001_ff3f_cumulative_factors.png](file:///c:/Users/admin/Desktop/neo-fund/research/outputs/figures/001_ff3f_cumulative_factors.png)
- [001_ff3f_regression_summary.png](file:///c:/Users/admin/Desktop/neo-fund/research/outputs/figures/001_ff3f_regression_summary.png)

---

## 4. Kết luận & Đề xuất Chính sách cho Quỹ `neo-fund`

### 4.1. Kết luận khoa học
1. **Về khả năng giải thích (RQ1 & RQ3):** Mô hình Fama-French 3 nhân tố giải thích từ **72.9% đến 88.8%** biến động lợi suất của cổ phiếu phi tài chính Việt Nam. Hệ số tải $\beta_{SMB}$ phân hóa rõ rệt giữa nhóm Small ($+0.74$ đến $+0.79$) và Big ($-0.18$ đến $-0.27$); hệ số $\beta_{HML}$ tăng đơn điệu từ nhóm Low B/M ($-0.31$ / $-0.45$) lên High B/M ($+0.50$ / $+0.74$). Kiểm định GRS ($p = 0.5941$) **không bác bỏ $H_{0,2}$**, xác nhận 3 nhân tố đã hấp thụ phần lớn lợi suất kỳ vọng của các danh mục.
2. **Về phần bù nhân tố (RQ2):** Trong mẫu 65 tháng (`2021-07` → `2026-11`), $HML$ đạt $+7.65\%/\text{năm}$ và $SMB$ đạt $+4.54\%/\text{năm}$, nhưng cả hai đều có độ biến động lớn nên **chưa bác bỏ được $H_{0,1}$** ($p > 0.49$). Do đó, không nên coi $SMB$ hay $HML$ là "lợi nhuận chắc chắn" trong ngắn/trung hạn.
3. **Giới hạn mẫu:** Rổ dữ liệu hiện tại chủ yếu gồm 69 mã phi tài chính thuộc VN100 (có thiên lệch vốn hóa lớn-vừa so với toàn thị trường HOSE/HNX), và chuỗi BCTC bắt đầu từ Q1/2021 nên 6 tháng đầu 2021 bị cắt do độ trễ 3 tháng.

### 4.2. Đề xuất chính sách vận hành `neo-fund`
1. **Chuẩn hóa đo lường Alpha thực chất (Risk-Adjusted Attribution):** Khi đánh giá hiệu quả danh mục Satellite/Core của `neo-fund` so với `VNINDEX`, không chỉ nhìn vượt trội tuyệt đối mà nên quy chiếu theo **3 nhân tố FF3F** để tách bạch phần lợi nhuận do nghiêng về Small-cap ($\beta_{SMB}$) hay Value ($\beta_{HML}$) với **Alpha thực sự** ($\alpha$) của chiến lược chọn mã.
2. **Quản trị rủi ro phong cách (Style Tilt):** Vì phần bù $HML$ ($+7.65\%/\text{năm}$) có tương quan thuận với thị trường ($\rho = +0.354$) trong khi $SMB$ có tương quan âm nhẹ ($\rho = -0.217$), quỹ có thể kết hợp cân bằng giữa cổ phiếu Giá trị (Value) và Tăng trưởng (Growth) theo từng pha Market Regime thay vì chỉ mua thuần một phong cách.
3. **Bổ sung metadata ngành vào hệ thống chính (Đề xuất kỹ thuật):** Nên bổ sung bước đồng bộ trường `sector` / `industry` (chuẩn ICB) vào bảng `public.market_tickers` ở Tầng 1 để các nghiên cứu định lượng sau này có thể lọc ngành tự động thay vì duy trì danh sách loại trừ thủ công.
