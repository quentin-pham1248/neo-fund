# neo-fund-research — Phân hệ Nghiên cứu Định lượng Độc lập

Sub-repository chuyên biệt phục vụ **nghiên cứu định lượng, kiểm định giả thuyết (hypothesis testing) và phân tích chuyên sâu** dựa trên dữ liệu đã thu thập tại Supabase của `neo-fund`, hoàn toàn **tách biệt và không ảnh hưởng** đến quy trình vận hành quỹ ở thư mục gốc.

---

## 1. Cấu trúc thư mục

```text
research/
├── README.md                        # Tài liệu hướng dẫn sub-repo nghiên cứu
├── pyproject.toml                   # Package độc lập (`neo-fund-research`)
├── .gitignore                       # Bỏ qua cache dữ liệu, biểu đồ tạm, .venv
├── src/neo_research/                # Thư viện dùng chung cho các nghiên cứu
│   ├── db.py                        # Kết nối READ-ONLY tới Supabase / PostgreSQL
│   ├── stats.py                     # Hàm thống kê & đánh giá hiệu suất định lượng
│   └── scaffold.py                  # Tạo nhanh thư mục nghiên cứu mới theo chuẩn
├── templates/                       # Mẫu chuẩn khoa học
│   ├── research_report_template.md  # Mẫu báo cáo nghiên cứu khoa học
│   └── study_notebook_template.py   # Mẫu script chạy mô hình định lượng
├── studies/                         # Nơi lưu từng đề tài nghiên cứu độc lập
│   └── 000_sample_template/         # Đề tài mẫu minh họa
└── outputs/                         # Đầu ra phụ trợ (biểu đồ, cache dữ liệu local)
    ├── figures/
    └── data_cache/
```

---

## 2. Quy trình Nghiên cứu Khoa học Chuẩn

Mỗi đề tài trong `studies/<id>_<ten_de_tai>/` tuân theo 4 giai đoạn:

1. **Câu hỏi nghiên cứu & Giả thuyết (`README.md`)**: Xác định rõ vấn đề thị trường/quỹ, câu hỏi nghiên cứu ($RQ$), giả thuyết không ($H_0$) và giả thuyết đối ($H_1$).
2. **Dữ liệu & Mô hình định lượng (`run_study.py`)**: Truy vấn dữ liệu **read-only** từ Supabase (`market_prices_daily`, `financial_fundamentals`, `financial_metrics`, `market_regime_weekly`, `stock_volume_profile`, `institutional_funds`, `fund_holdings`, `corporate_events`, `analytics.*`), xây dựng mô hình và chạy kiểm định thống kê / backtest.
3. **Kết quả tính toán (`outputs/figures/`, bảng số liệu)**: Ghi nhận đầy đủ các chỉ số kiểm định ($t$-stat, $p$-value, Sharpe, Max Drawdown, IC, Win-rate, phân tích độ nhạy).
4. **Kết luận & Đề xuất chính sách (`report.md`)**: Đánh giá chấp nhận/bác bỏ $H_0$, nêu giới hạn mô hình và đề xuất cụ thể việc tích hợp hoặc điều chỉnh quy chế quỹ `neo-fund` (nếu có).

---

## 3. Cài đặt & Sử dụng

### Cài đặt (dùng chung `.venv` ở root hoặc tạo `.venv` riêng trong `research/`)
```powershell
# Từ thư mục research/
pip install -e .
```

`neo_research.db` tự động tìm file `.env` ở `research/.env` hoặc fallback về `../.env` (file `.env` của `neo-fund`), sử dụng các biến `SUPABASE_URL`, `SUPABASE_KEY`, `SUPABASE_DB_URL`.

### Tạo một đề tài nghiên cứu mới
```powershell
# Dùng CLI sau khi pip install -e .
neo-research-new 001_momentum_vn100 --title "Kiểm định hiệu quả Momentum trên rổ VN100"

# Hoặc chạy trực tiếp bằng Python:
python -m neo_research.scaffold 001_momentum_vn100 --title "Kiểm định hiệu quả Momentum trên rổ VN100"
```

Lệnh trên sẽ tự động tạo `studies/001_momentum_vn100/` gồm `README.md`, `run_study.py` và `report.md` theo đúng chuẩn khoa học.
