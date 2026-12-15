# VN Solo Fund — Hệ thống Quản lý Quỹ Đầu tư Cá nhân

Hệ thống tự động thu thập dữ liệu thị trường chứng khoán Việt Nam (VNINDEX, VN30, VN100), phân tích định lượng (kỹ thuật + cơ bản), tính toán NAV / Time-Weighted Return (TWR) chuẩn quỹ, lưu trữ trên **Supabase PostgreSQL**, xuất báo cáo Markdown tự động qua **GitHub Actions** và trực quan hóa trên **Power BI Desktop**.

---

## 1. Kiến trúc tổng quan

```text
Vietcap IQ / VCI Data  ──▶  Collector Agent  ──▶  Supabase PostgreSQL
                                                       │
Analyzer Agent (MA/RSI/FA Score) ──────────────────────┤
NAV Calculator (Avg Cost, TWR, Tax 0.1%) ──────────────┤
                                                       ▼
Reporter Agent ──▶ reports/daily/ & reports/weekly/    Analytics Views (analytics.*)
                                                       │
                                                       ▼
                                                 Power BI Desktop
```

### Cấu trúc thư mục chính
- `src/fund/providers/` — Kết nối dữ liệu Vietcap (`VietcapProvider`) và dữ liệu giả lập (`MockMarketDataProvider`).
- `src/fund/db/` — Cấu hình, kết nối Supabase và `Repository` thao tác dữ liệu.
- `src/fund/agents/` — Các agent: `collector`, `analyzer`, `nav_calculator`, `reporter`.
- `src/fund/cli.py` — Giao diện dòng lệnh `fund` (Typer CLI).
- `supabase/migrations/` — Schema cơ sở dữ liệu (`001_initial_schema.sql`) và Analytics Views (`002_analytics_views.sql`).
- `powerbi/` — Hướng dẫn kết nối và thiết kế Dashboard 4 trang trên Power BI Desktop.
- `reports/` — Báo cáo ngày (`daily/`), báo cáo tuần (`weekly/`) và luận điểm đầu tư (`theses/`).
- `.github/workflows/` — Pipeline tự động chạy hàng ngày (`daily_pipeline.yml`) và cuối tuần (`weekly_report.yml`).

---

## 2. Cài đặt & Cấu hình ban đầu

### Yêu cầu hệ thống
- Python **>= 3.11**
- Tài khoản & Project **Supabase** (PostgreSQL)
- **Power BI Desktop** (Windows, tùy chọn cho phần Dashboard)

### Bước 1: Cài đặt thư viện
```bash
git clone <your-repo-url>
cd vn-solo-fund
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -e .
```

### Bước 2: Khởi tạo Database trên Supabase
1. Mở **Supabase Dashboard** → **SQL Editor**.
2. Chạy lần lượt nội dung 2 file migration:
   - `supabase/migrations/001_initial_schema.sql`
   - `supabase/migrations/002_analytics_views.sql`

### Bước 3: Cấu hình biến môi trường (`.env`)
Sao chép `.env.example` thành `.env` và điền thông tin Supabase của bạn:
```bash
cp .env.example .env
```
Các biến cần thiết trong `.env`:
- `SUPABASE_URL`: URL project Supabase
- `SUPABASE_KEY`: Service role key (hoặc anon key có quyền phù hợp)
- `SUPABASE_DB_URL`: Chuỗi kết nối PostgreSQL (`postgresql://...`)
- `VIETCAP_RATE_LIMIT_SEC`: Thời gian nghỉ giữa các request tới Vietcap (mặc định `0.4` giây)

---

## 3. Backfill dữ liệu lịch sử từ năm 2021

Sau khi cấu hình `.env` và chạy migrations, thực hiện đồng bộ toàn bộ danh sách mã (VNINDEX, VN30, VN100), giá OHLCV hàng ngày và báo cáo tài chính từ `2021-01-01` đến hiện tại:

```bash
fund backfill --start-date 2021-01-01
```

*(Tùy chọn: dùng `--mock` nếu muốn chạy thử nghiệm bằng dữ liệu giả lập trước khi kết nối dữ liệu thật.)*

---

## 4. Hướng dẫn sử dụng CLI (`fund`)

Kiểm tra danh sách lệnh và tham số hỗ trợ:
```bash
fund --help
```

Các lệnh chính:

1. **Nạp / rút tiền mặt (`cash-in`):**
   ```bash
   fund cash-in --amount 100000000 --date 2026-12-15 --note "Nạp vốn ban đầu"
   ```

2. **Ghi nhận giao dịch mua / bán (`trade`):**
   - Mua cổ phiếu (hỗ trợ tính giá vốn bình quân, phí giao dịch):
     ```bash
     fund trade --symbol IDC --side BUY --quantity 1000 --price 55000 --date 2026-12-15
     ```
   - Bán cổ phiếu (tự động áp dụng thuế bán 0.1% theo quy định TTCK Việt Nam + phí):
     ```bash
     fund trade --symbol IDC --side SELL --quantity 500 --price 60000 --date 2026-12-20
     ```

3. **Chạy pipeline hàng ngày (`run-daily`):**
   Đồng bộ giá & BCTC mới nhất, chạy `analyzer` chấm điểm tín hiệu (0–100), tính NAV & TWR, và xuất báo cáo Markdown vào `reports/daily/`:
   ```bash
   fund run-daily
   ```

---

## 5. Tự động hóa với GitHub Actions

Repository đã cấu hình sẵn 2 workflow trong `.github/workflows/`:
- `daily_pipeline.yml`: Tự động chạy lúc **15:30 ICT (Thứ 2 – Thứ 6)** sau giờ đóng cửa thị trường, thực thi `fund run-daily` và commit báo cáo mới vào `reports/`.
- `weekly_report.yml`: Tự động chạy vào **Chủ nhật hàng tuần**, tổng hợp báo cáo tuần và commit vào `reports/weekly/`.

Để kích hoạt trên GitHub, vào **Settings → Secrets and variables → Actions** của repository và thêm các **Repository secrets**:
- `SUPABASE_URL`
- `SUPABASE_KEY`
- `SUPABASE_DB_URL`

---

## 6. Kết nối Power BI Desktop

Hệ thống cung cấp sẵn 3 Analytics Views tối ưu cho BI trong schema `analytics`:
- `analytics.v_current_holdings` — Danh mục đang nắm giữ & lãi/lỗ chưa thực hiện
- `analytics.v_nav_performance` — Lịch sử NAV, TWR lũy kế, Drawdown & so sánh VNINDEX
- `analytics.v_agent_signal_board` — Bảng tín hiệu kỹ thuật & cơ bản mới nhất cho từng mã

Xem hướng dẫn chi tiết từng bước kết nối, công thức DAX và thiết kế Dashboard 4 trang tại:
👉 [powerbi/powerbi_setup_guide.md](powerbi/powerbi_setup_guide.md)

---

## 7. Kiểm thử (Testing)

Chạy bộ unit test bằng `pytest`:
```bash
pytest tests/ -v
```
