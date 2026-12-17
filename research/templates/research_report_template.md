# Báo cáo Nghiên cứu Định lượng: {{TITLE}}

- **Mã nghiên cứu:** `{{STUDY_ID}}`
- **Ngày hoàn thành:** {{DATE}}
- **Tác giả:** neo-fund Research

---

## Tóm tắt điều hành (Executive Summary)
*(Tóm tắt ngắn gọn trong 3–5 câu: Vấn đề nghiên cứu, kết quả chính, và quyết định chấp nhận/bác bỏ giả thuyết.)*

---

## 1. Câu hỏi Nghiên cứu & Giả thuyết (Research Questions & Hypotheses)

### 1.1. Câu hỏi nghiên cứu
- **RQ1:** ...
- **RQ2:** ...

### 1.2. Giả thuyết kiểm định
- **$H_0$ (Null Hypothesis):** ...
- **$H_1$ (Alternative Hypothesis):** ...

---

## 2. Dữ liệu & Phương pháp Định lượng (Data & Methodology)

### 2.1. Nguồn dữ liệu (Supabase Read-Only)
- **Bảng / View sử dụng:** `public.market_prices_daily`, ...
- **Khoảng thời gian:** `YYYY-MM-DD` đến `YYYY-MM-DD`
- **Tiêu chí lọc mẫu / Xử lý ngoại lai:** ...

### 2.2. Mô hình định lượng
- **Định nghĩa biến / Tín hiệu ($X_t$):** ...
- **Biến mục tiêu ($Y_{t+h}$):** ...
- **Kiểm định thống kê & Backtest:** Mô tả chi phí giao dịch giả định (ví dụ: phí `0.15%`, thuế bán `0.10%`), độ trễ khớp lệnh ($T+1$), phương pháp kiểm định ($t$-test, Spearman Rank IC, Walk-forward).

---

## 3. Kết quả Tính toán (Empirical Results)

### 3.1. Bảng thống kê hiệu suất & Kiểm định giả thuyết
| Chỉ số | Giá trị | Ngưỡng tham chiếu / Ghi chú |
|---|---:|---|
| Số quan sát ($N$) | | |
| Lợi suất năm hóa (Ann. Return) | | |
| Biến động năm hóa (Ann. Volatility) | | |
| Sharpe Ratio | | |
| Max Drawdown | | |
| Win Rate | | |
| $t$-statistic | | |
| $p$-value | | Ngưỡng ý nghĩa $\alpha = 0.05$ |

### 3.2. Phân tích độ nhạy & Biểu đồ
- *(Chèn link biểu đồ từ `../../outputs/figures/...` nếu có)*
- Kiểm tra tính ổn định qua các giai đoạn Market Regime khác nhau (Bull / Sideways / Bear).

---

## 4. Kết luận & Đề xuất Chính sách cho Quỹ (Conclusions & Policy Recommendations)

### 4.1. Kết luận khoa học
- Chấp nhận hay bác bỏ $H_0$? Vì sao?
- Các rủi ro & giới hạn của nghiên cứu (overfitting, survivorship bias, thanh khoản...).

### 4.2. Đề xuất chính sách vận hành `neo-fund`
- **Đề xuất cụ thể:** (Ví dụ: Bổ sung tín hiệu vào `MarketAnalyzer`, hoặc điều chỉnh tỷ trọng Core-Satellite trong `docs/01_investment_charter.md`, hoặc **Không áp dụng** nếu $p$-value > 0.05).
- **Bước tiếp theo:** ...
