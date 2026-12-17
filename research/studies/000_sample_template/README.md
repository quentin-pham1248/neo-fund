# Nghiên cứu mẫu: Kiểm định hiệu quả bộ lọc Trend MA20/MA50 trên VNINDEX

- **Mã nghiên cứu:** `000_sample_template`
- **Ngày khởi tạo:** 2026-12-17
- **Trạng thái:** Mẫu minh họa (Template Study)

## 1. Bối cảnh & Câu hỏi nghiên cứu (Research Questions)
- **RQ1:** Liệu việc chỉ nắm giữ thị trường khi `MA20 > MA50` trên `VNINDEX` có tạo ra lợi suất điều chỉnh theo rủi ro (Sharpe) cao hơn chiến lược Buy & Hold hay không?

## 2. Giả thuyết khoa học (Hypotheses)
- **$H_0$ (Giả thuyết không):** Lợi suất kỳ vọng hàng ngày của chiến lược lọc xu hướng MA20/MA50 bằng $0$ ($\mu \le 0$).
- **$H_1$ (Giả thuyết đối):** Lợi suất kỳ vọng hàng ngày của chiến lược lọc xu hướng MA20/MA50 lớn hơn $0$ ($\mu > 0$) với mức ý nghĩa $\alpha = 0.05$.

## 3. Dữ liệu & Phạm vi
- **Bảng Supabase sử dụng (Read-only):** `public.market_prices_daily`
- **Giai đoạn mẫu:** `2021-01-01` → hiện tại
- **Mã đại diện:** `VNINDEX`

## 4. Phương pháp & Mô hình định lượng
- Tính đường trung bình động `MA20` và `MA50` theo giá đóng cửa (`close`).
- Tín hiệu vị thế tại cuối ngày $t$: $S_t = 1$ nếu $\text{MA20}_t > \text{MA50}_t$, ngược lại $S_t = 0$.
- Áp dụng độ trễ $T+1$ (tránh look-ahead bias): lợi suất ngày $t$ được tính bằng $r_t^{\text{strat}} = S_{t-1} \times r_t$.
- Kiểm định bằng `one_sample_ttest`, đánh giá Sharpe Ratio và Max Drawdown qua `neo_research.stats.summarize_backtest`.
