# Báo cáo Nghiên cứu Định lượng: Kiểm định bộ lọc Trend MA20/MA50 trên VNINDEX

- **Mã nghiên cứu:** `000_sample_template`
- **Ngày hoàn thành:** 2026-12-17
- **Tác giả:** neo-fund Research

---

## Tóm tắt điều hành (Executive Summary)
Đây là báo cáo mẫu minh họa cấu trúc chuẩn cho một nghiên cứu định lượng trong phân hệ `research/`. Chạy `python run_study.py` (khi đã cấu hình `.env` kết nối Supabase) để điền số liệu thực tế vào Bảng 3.1.

---

## 1. Câu hỏi Nghiên cứu & Giả thuyết
- **RQ1:** Bộ lọc xu hướng `MA20 > MA50` trên `VNINDEX` có cải thiện Sharpe Ratio và giảm Max Drawdown so với Buy & Hold không?
- **$H_0$:** Lợi suất kỳ vọng hàng ngày của chiến lược $\mu \le 0$.
- **$H_1$:** Lợi suất kỳ vọng hàng ngày của chiến lược $\mu > 0$ ($\alpha = 0.05$).

---

## 2. Dữ liệu & Phương pháp Định lượng
- **Nguồn dữ liệu:** `public.market_prices_daily` (Read-only từ Supabase).
- **Mô hình:** $r_t^{\text{strat}} = \mathbb{I}(\text{MA20}_{t-1} > \text{MA50}_{t-1}) \cdot r_t$.

---

## 3. Kết quả Tính toán
| Chỉ số | Buy & Hold | MA20 > MA50 | Ghi chú |
|---|---:|---:|---|
| Số quan sát ($N$) | *(chạy script)* | *(chạy script)* | |
| Ann. Return | | | |
| Sharpe Ratio | | | |
| Max Drawdown | | | |
| $t$-stat / $p$-value | | | |

---

## 4. Kết luận & Đề xuất Chính sách cho Quỹ
- *(Sau khi có kết quả thực nghiệm, ghi nhận quyết định chấp nhận/bác bỏ $H_0$ và đề xuất có tích hợp vào `MarketRegimeCalculator` của hệ thống chính hay không.)*
