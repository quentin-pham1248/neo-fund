# neo-fund — Hệ thống Quản lý Quỹ Đầu tư Cá nhân

Hệ thống quản lý quỹ đầu tư cổ phiếu cá nhân tại thị trường Việt Nam (`VNINDEX`, `VN30`, `VN100`), kết hợp **Tầng 1 Tự động hóa phi AI** (thu thập dữ liệu, tính toán chỉ số định lượng, VSA/Wyckoff, Volume Profile, NAV/TWR/Margin, xuất báo cáo chuẩn) với **Tầng 2 Hội đồng 4 AI Agents** (phân tích, phản biện độc lập theo luật quỹ) và **Nhà đầu tư ra quyết định cuối cùng (Human-in-the-Loop)**.

---

## 1. Kiến trúc & Nguyên tắc Vận hành

```text
TẦNG 1 (100% Python thuần, tự động)
Vietcap IQ / VCI Data ──▶ DataCollector ──▶ Supabase PostgreSQL
                                                  │
   MarketAnalyzer (MA/RSI/VSA/Volume Profile) ────┤
   NavCalculator (TWR, Margin, Compliance) ───────┤
                                                  ▼
   ReportGenerator ──▶ reports/ (daily, weekly)   Analytics Views (analytics.*) ──▶ Power BI Desktop
                                                  │
                                                  ▼
TẦNG 2 (4 AI Agents — Chạy theo yêu cầu)
   Market Regime Analyst + Stock Analyst ──▶ Portfolio Manager / Devil's Advocate ──▶ Decision Memo ──▶ User (fund trade)
```

### Cấu trúc thư mục chính
- `config/` — Cấu hình rổ Core `core_basket.json` (`CORE_DIAMOND10_HPG_EW`: 10 mã equal-weight 10%).
- `docs/` — Bộ Văn bản Hành chính & Quy chế Vận hành Quỹ `neo-fund` ([docs/README.md](docs/README.md)).
- `src/fund/providers/` — Kết nối dữ liệu Vietcap (`VietcapProvider`) và dữ liệu giả lập (`MockMarketDataProvider`).
- `src/fund/db/` — Cấu hình, kết nối Supabase và `FundRepository` thao tác dữ liệu.
- `src/fund/agents/` — Các engine Tầng 1: `collector`, `fund_collector` (thu thập danh mục cổ phiếu của các quỹ đầu tư), `analyzer` (MA/RSI, `MarketRegimeCalculator`, `VolumeProfileCalculator`), `nav_calculator` (NAV hai sleeve CORE/SATELLITE, TWR, Attribution, Margin, Compliance), `reporter`.
- `src/fund/cli.py` — Giao diện dòng lệnh `fund` (Typer CLI).
- `src/fund/audit_exporter.py` — Bộ xuất dữ liệu công khai ẩn số vốn (`NAV/unit`, `%` tỷ trọng, chuỗi **SHA-256 hash-chain**).
- `scripts/` — `export_audit_data.py` (xuất 3 file JSON chuẩn hóa sang `web/public/data/`) và `verify_audit.py` (kiểm chứng độc lập chuỗi hash & ràng buộc ẩn số vốn).
- `web/` — Giao diện **Public Track Record Dashboard** (`Vite + React + Tailwind CSS + Recharts`, **GitHub Light Theme**), deploy tĩnh lên **GitHub Pages** gồm 4 tab: **Overview**, **Holdings**, **Activity**, **Audit & Verify**.
- `supabase/migrations/` — Schema cơ sở dữ liệu (`001_initial_schema.sql` đến `010_core_satellite_sleeves.sql`).
- `powerbi/` — Hướng dẫn kết nối và thiết kế Dashboard 4 trang trên Power BI Desktop.
- `reports/` — Báo cáo ngày (`daily/`), báo cáo tuần (`weekly/`) và báo cáo doanh nghiệp (`theses/`). Không commit file CSV giao dịch/hiệu suất lên GitHub — toàn bộ dữ liệu giao dịch và NAV được lưu trên Supabase.
- `research/` — Phân hệ Nghiên cứu Định lượng Độc lập `neo-fund-research` (truy vấn read-only từ Supabase, kiểm định giả thuyết & nghiên cứu chuyên sâu; xem [research/README.md](research/README.md)).
- `.github/workflows/` — Pipeline tự động chạy hàng ngày (`daily_pipeline.yml`), hàng tuần (`weekly_report.yml`), đồng bộ danh mục các quỹ cổ phiếu mỗi 4 tuần (`funds_sync.yml`), đồng bộ dữ liệu fundamentals mỗi 12 tuần (`fundamentals_sync.yml`), và kiểm thử tự động (`ci.yml`).

---

## 2. Cài đặt & Cấu hình ban đầu

### Yêu cầu hệ thống
- Python **>= 3.11**
- Tài khoản & Project **Supabase** (PostgreSQL)
- **Power BI Desktop** (Windows, tùy chọn cho phần Dashboard)

### Bước 1: Cài đặt thư viện
```bash
git clone https://github.com/quentin-pham1248/neo-fund.git
cd neo-fund
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -e .
```

### Bước 2: Khởi tạo Database trên Supabase
1. Mở **Supabase Dashboard** → **SQL Editor** (hoặc dùng `supabase_mcp`).
2. Chạy lần lượt các file migration trong `supabase/migrations/`:
   - `001_initial_schema.sql` → `010_core_satellite_sleeves.sql`

### Bước 3: Cấu hình biến môi trường (`.env`)
Sao chép `.env.example` thành `.env` và điền thông tin Supabase:
```bash
cp .env.example .env
```
Các biến cần thiết: `SUPABASE_URL`, `SUPABASE_KEY`, `SUPABASE_DB_URL`, `VIETCAP_RATE_LIMIT_SEC` (mặc định `0.4`). Để đồng bộ danh mục các quỹ đầu tư từ Vietcap IQ, bổ sung `VIETCAP_ACCESS_TOKEN` (hoặc `VIETCAP_USERNAME`, `VIETCAP_PASSWORD`, `VIETCAP_REFRESH_TOKEN`).

---

## 3. Backfill dữ liệu lịch sử & Vận hành CLI (`fund`)

Đồng bộ danh sách mã (`VNINDEX`, `VN30`, `VN100`), giá OHLCV và BCTC từ `2021-01-01`:
```bash
fund backfill --start-date 2021-01-01
```
*(Dùng `--mock` nếu muốn chạy thử nghiệm bằng dữ liệu giả lập.)*

Các lệnh vận hành chính:
1. **Nạp / rút tiền mặt (`cash-in`):**
   Mặc định khi không truyền `--sleeve`, `cash-in` tự động chia **40% CORE / 60% SATELLITE** (tạo 2 dòng `DEPOSIT`). Truyền `--sleeve core|satellite` để nạp 100% vào một sleeve cụ thể.
   ```bash
   fund cash-in --amount 100000000 --date 2026-12-15 --note "Nạp vốn ban đầu"
   fund cash-in --amount 50000000 --sleeve satellite --date 2026-12-15
   ```
2. **Ghi nhận giao dịch mua / bán (`trade`) & điều chuyển tiền nội bộ (`transfer-cash`):**
   Core dùng rổ `CORE_DIAMOND10_HPG_EW` (10 mã equal-weight 10%: `MWG, GMD, FPT, TCB, MBB, VPB, HDB, REE, ACB, HPG`); `FUEVFVND` được giữ làm **shadow benchmark**. Thêm `--sleeve core|satellite` (mặc định `satellite`) cho `trade`, `dividend`, `corporate-action`.
   ```bash
   fund trade --symbol FPT --side BUY --quantity 1000 --price 120000 --sleeve core --date 2026-12-21
   fund transfer-cash --from core --to satellite --amount 10000000 --note "Tái cân bằng 40:60"
   ```
3. **Đồng bộ rổ Core (`sync-core-basket`) & phân lớp hiệu quả (`attribution`):**
   ```bash
   fund sync-core-basket --config config/core_basket.json
   fund attribution --from 2026-12-21 --to 2026-12-31
   ```
4. **Chạy pipeline hàng ngày (`run-daily`):**
   ```bash
   fund run-daily
   # Bỏ qua đồng bộ fundamentals (dùng trong daily_pipeline.yml):
   fund run-daily --no-fundamentals
   ```
5. **Đồng bộ riêng dữ liệu fundamentals (`sync-fundamentals`):**
   ```bash
   fund sync-fundamentals
   # Hoặc chỉ định năm bắt đầu:
   fund sync-fundamentals --start-year 2024
   ```
6. **Chạy đánh giá Market Regime & Báo cáo tuần (`run-weekly`):**
   ```bash
   fund run-weekly
   ```
6. **Kiểm tra tuân thủ phân bổ vốn Core-Satellite (40:60) & Margin (`check-compliance`):**
   *Lưu ý: Trần 10%/mã và quy tắc `RISK_OFF` bank=0% CHỈ áp dụng cho **SATELLITE** (không áp dụng cho **CORE**).*
   ```bash
   fund check-compliance
   ```
7. **Đồng bộ & tra cứu danh mục top 10 cổ phiếu nắm giữ theo từng tháng của các quỹ đầu tư (`sync-funds`, `fund-holdings`):**
   ```bash
   # Đồng bộ lịch sử top 10 cổ phiếu lớn nhất mỗi quỹ từ Vietcap IQ (yêu cầu VIETCAP_ACCESS_TOKEN hợp lệ)
   fund sync-funds --from-month 2021-01
   # Hoặc chỉ lấy kỳ mới nhất (API cũ):
   fund sync-funds --current-only
   fund fund-holdings --symbol FPT
   ```
8. **Đồng bộ sự kiện doanh nghiệp (`sync-events`):**
   ```bash
   fund sync-events --from-date 2021-01-01 --to-date 2027-12-31
   ```

> **Chính sách dữ liệu:** Không commit file CSV giao dịch hay hiệu suất lên GitHub. Toàn bộ dữ liệu sổ cái, NAV ngày và phân lớp hiệu quả được lưu trực tiếp trên **Supabase**.

---

## 4. Tự động hóa với GitHub Actions & CI

- `daily_pipeline.yml`: Tự động chạy lúc **09:00 ICT (Thứ 3 – Thứ 7)** để lấy dữ liệu phiên giao dịch hôm trước do API chưa cập nhật trong ngày (bắt đầu từ **21/12/2026**), thực thi `fund run-daily --no-fundamentals`, `scripts/export_audit_data.py` và `scripts/verify_audit.py`, rồi commit báo cáo ngày & `web/public/data/*.json`.
- `fundamentals_sync.yml`: Tự động chạy mỗi **12 tuần** (84 ngày, Chủ Nhật 09:00 ICT, bắt đầu lần đầu vào **07/02/2027**), thực thi `fund sync-fundamentals` để đồng bộ dữ liệu BCTC/fundamentals từ Vietcap lên Supabase.
- `pages.yml`: Tự động build `web/` (`npm ci && npm run build`) và deploy `web/dist` lên **GitHub Pages** mỗi khi push vào `web/**` trên `main` hoặc chạy thủ công (`workflow_dispatch`).
- `weekly_report.yml`: Tự động chạy lúc **09:00 ICT (Chủ nhật hàng tuần)** (bắt đầu từ **27/12/2026**), thực thi `fund run-weekly` (tính Market Regime, Volume Profile, Benchmark, đẩy dữ liệu lên Supabase) và tự động commit/push báo cáo `reports/weekly/*.md` lên repo.
- `funds_sync.yml`: Tự động chạy mỗi **4 tuần** (Chủ nhật 09:00 ICT) để đồng bộ danh sách các quỹ cổ phiếu (loại trừ quỹ trái phiếu) và danh mục nắm giữ từ Vietcap IQ lên Supabase.
- `ci.yml`: Tự động chạy `pytest tests/ -v` và smoke-test `--dry-run` các lệnh CLI trên mọi `push` và `pull_request` vào nhánh `main` (kết hợp local git hook `.git/hooks/pre-push` kiểm tra test trước khi đẩy code).

Thêm các **Repository secrets** tại **Settings → Secrets and variables → Actions**: `SUPABASE_URL`, `SUPABASE_KEY`, `SUPABASE_DB_URL`, cùng với `VIETCAP_ACCESS_TOKEN` (và tùy chọn `VIETCAP_USERNAME`, `VIETCAP_PASSWORD`, `VIETCAP_REFRESH_TOKEN`).

---

## 5. Public Auditable Dashboard (GitHub Pages)

Dashboard công khai cho phép người ngoài đối chiếu hiệu suất `neo-fund` (tổng và tách `CORE`/`SATELLITE`) so với `VNINDEX` và `FUEVFVND`, xem danh mục đang nắm giữ theo `%` mà **không lộ số vốn VND hay số lượng cổ phiếu**:

```bash
# Xuất dữ liệu từ Supabase (hoặc thêm --mock để tạo dữ liệu mẫu)
python scripts/export_audit_data.py

# Kiểm chứng độc lập chuỗi SHA-256 hash-chain và tổng tỷ trọng = 100.00%
python scripts/verify_audit.py

# Chạy giao diện local
cd web && npm install && npm run dev
```

Để bật xuất bản: vào **Settings → Pages → Source: `GitHub Actions`**.

---

## 6. Kiểm thử (Testing)

```bash
pytest tests/ -v
```
