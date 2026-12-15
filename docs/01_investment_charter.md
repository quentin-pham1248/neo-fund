# DOC-01: Hiến chương & Triết lý Đầu tư — neo-fund

## 1. Giới thiệu chung
**neo-fund** là quỹ đầu tư cổ phiếu cá nhân (Solo Fund) hoạt động trên thị trường chứng khoán Việt Nam (`VNINDEX`, `VN30`, `VN100`), kết hợp giữa **phân tích cơ bản doanh nghiệp**, **phân tích định lượng / hành vi giá & khối lượng (VSA, Wyckoff, Volume Profile)** và **hệ thống quản trị dữ liệu tự động**.

- **Chỉ số tham chiếu (Benchmark):** `VNINDEX`
- **Đơn vị tiền tệ hạch toán:** `VND`
- **Phương pháp đo lường hiệu suất:** Time-Weighted Return (`TWR`), Max Drawdown, Alpha/Beta so với `VNINDEX` (tính ròng sau thuế, phí giao dịch và chi phí lãi vay Margin).

---

## 2. Triết lý Đầu tư Cốt lõi

### 2.1. Nguyên tắc Bộ lọc 2 Lớp (Top-Down + Bottom-Up)
Mọi quyết định giải ngân mới của **neo-fund** chỉ được thực hiện khi vượt qua đồng thời 2 lớp bộ lọc độc lập:
1. **Lớp 1 — Điều kiện Thị trường Chung (Market Regime):** Đánh giá định kỳ hàng tuần qua xu hướng `VNINDEX`, `VN30`, mẫu hình **VSA / Wyckoff** và cấu trúc độ rộng thị trường để xác định trạng thái (**Risk-On / Neutral / Risk-Off**). Không mở vị thế mới khi thị trường ở trạng thái **Risk-Off**.
2. **Lớp 2 — Diễn biến & Chất lượng Cổ phiếu (`Watchlist`):** Chỉ giao dịch các cổ phiếu thuộc danh mục **`Watchlist`** (được sàng lọc và cập nhật hàng quý bằng Báo cáo Phân tích Doanh nghiệp toàn diện: Cơ bản + Kỹ thuật tập trung **Volume Profile**), kết hợp tín hiệu điểm mua **VSA / Wyckoff** và sức mạnh tương đối (`RS`).

### 2.2. Chiến lược Phân bổ Vốn Core-Satellite & Margin Linh hoạt
Quỹ vận hành theo mô hình **Core-Satellite** nhằm cân bằng giữa tăng trưởng dài hạn ổn định và khả năng tìm kiếm Alpha chủ động:
- **Hợp phần Core (`40%` Vốn tự có):** Nắm giữ dài hạn chứng chỉ quỹ ETF **`FUEVFVND`** (VN DIAMOND). Phần vốn này không dùng để giao dịch ngắn hạn; trong kịch bản thị trường rủi ro nhất (`Risk-Off` sâu), quỹ chỉ duy trì duy nhất `40%` NAV tại `FUEVFVND` và giữ `60%` tiền mặt.
- **Hợp phần Satellite (`60%` Vốn tự có còn lại):**
  - *Nhóm Ngân hàng (`20% – 30%` Vốn tự có):* Cổ phiếu Ngân hàng thuộc `Watchlist`, điều chỉnh tỷ trọng theo mức Margin đang sử dụng; được phép **hạ về `0%`** khi thị trường chuyển sang `Risk-Off`.
  - *Nhóm Satellite khác (`30% – 40%` Vốn tự có):* Cổ phiếu phi Ngân hàng thuộc `Watchlist`.
- **Đòn bẩy Margin (`0% – 40%` Vốn tự có):** Chỉ kích hoạt tối đa `20%–40%` khi thị trường `Risk-On` và danh mục đang có lãi đệm. Bắt buộc đưa Margin về `0%` khi thị trường `Neutral` hoặc `Risk-Off`.

### 2.3. Kỷ luật Quản trị Rủi ro
- **Trần tập trung:** Tối đa **`10%` Vốn tự có** cho mỗi mã cổ phiếu ngoài Core.
- **Quy mô lệnh chuẩn:** Mỗi lệnh giao dịch ứng với **`3% – 5%` Vốn tự có** (chia 2–3 nhịp giải ngân), rủi ro tối đa trên mỗi lệnh không quá `1%–2%` NAV.
- **Bảo vệ vốn:** Tuân thủ cắt lỗ cứng (`-7%` đến `-8%` từ giá vốn) hoặc cắt lỗ kỹ thuật theo VSA / Volume Profile; không bình quân giá xuống.

---

## 3. Nguyên tắc Human-in-the-Loop
1. **Tự động hóa phi cảm xúc:** Toàn bộ thu thập dữ liệu, tính toán chỉ số, hạch toán NAV/Margin và xuất báo cáo định kỳ do hệ thống code thuần (Tầng 1) thực hiện.
2. **Phản biện độc lập bằng AI:** Các AI Agents (Tầng 2) chỉ được sử dụng để phân tích, đối chiếu và phản biện dựa trên dữ liệu đã chuẩn hóa; không tự ý tính toán lại số liệu thô hoặc đặt lệnh.
3. **Quyền quyết định tối cao:** **Chủ đầu tư (Fund Principal)** là người duy nhất ra quyết định giao dịch cuối cùng.
