# DOC-02: Cơ cấu Tổ chức & Phân quyền — neo-fund

## 1. Mô hình Quản trị 3 Cấp

**neo-fund** được tổ chức theo mô hình tách bạch giữa **Người ra quyết định**, **Hệ thống tính toán định lượng (Tầng 1)** và **Hội đồng AI Phân tích & Phản biện (Tầng 2)**:

```text
+-----------------------------------------------------------------------+
|  CẤP 1: CHỦ ĐẦU TƯ (FUND PRINCIPAL) — Quyết định Cuối cùng            |
|  Phê duyệt Watchlist quý | Ra lệnh Mua/Bán | Duyệt Tái cân bằng       |
+-----------------------------------+-----------------------------------+
                                    ▲
                                    | Decision Memo & Báo cáo Tuần
+-----------------------------------+-----------------------------------+
|  CẤP 2 (TẦNG 2): HỘI ĐỒNG 4 AI AGENTS (Chạy theo yêu cầu)             |
|  - Agent 1: Market Regime Analyst (Thị trường chung)                  |
|  - Agent 2: Stock & Thesis Analyst (Cổ phiếu Watchlist)               |
|  - Agent 3: Portfolio Manager (Tuần) / Devil's Advocate (Khi có lệnh) |
|  - Agent 4: Decision Memo Synthesizer (Tổng hợp phương án)            |
+-----------------------------------+-----------------------------------+
                                    ▲
                                    | Chỉ đọc: Supabase + Reports Markdown
+-----------------------------------+-----------------------------------+
|  CẤP 3 (TẦNG 1): HỆ THỐNG TỰ ĐỘNG PHI AI (src/fund/)                  |
|  DataCollector -> MarketAnalyzer -> NavCalculator -> ReportGenerator  |
+-----------------------------------------------------------------------+
```

---

## 2. Chức năng & Nhiệm vụ từng Bộ phận

### 2.1. Chủ đầu tư (Fund Principal)
- Thiết lập và phê duyệt sửa đổi Hiến chương, tỷ trọng phân bổ vốn và khẩu vị rủi ro của **neo-fund**.
- Phê duyệt danh mục `Watchlist` định kỳ hàng quý sau khi rà soát Báo cáo Doanh nghiệp.
- Kích hoạt Tầng 2 (Hội đồng AI Agents) khi cần phân tích đầu tư và là **người duy nhất ra quyết định giao dịch cuối cùng** (`fund trade`).

### 2.2. Tầng 1 — Hệ thống Tự động Phi AI (`src/fund/`)
Vận hành 100% bằng mã nguồn Python thuần, không sử dụng AI/LLM để đảm bảo tính chính xác số học:
- **`DataCollector`** ([collector.py](../src/fund/agents/collector.py)): Thu thập giá OHLCV, thông tin mã, BCTC từ Vietcap (`VietcapProvider`) lưu vào Supabase.
- **`MarketAnalyzer`** ([analyzer.py](../src/fund/agents/analyzer.py)): Tính toán chỉ báo kỹ thuật (`MA`, `RSI(14)`), chấm điểm cơ bản, tính `MarketRegime` hàng tuần và `VolumeProfile` cho `Watchlist`.
- **`NavCalculator`** ([nav_calculator.py](../src/fund/agents/nav_calculator.py)): Tính NAV, TWR, thuế/phí, hạch toán dư nợ/lãi vay Margin tách riêng 2 tiểu danh mục **`CORE` / `SATELLITE`**, phân bổ cổ tức/cổ phiếu thưởng theo từng sleeve, tính hiệu quả đa lớp (`compute_layer_attribution`) và kiểm tra tuân thủ tỷ lệ **`40:60`** (trần `10%`/mã & `RISK_OFF` chỉ áp dụng cho `SATELLITE`).
- **`ReportGenerator`** ([reporter.py](../src/fund/agents/reporter.py)): Render tự động các báo cáo Markdown định kỳ theo mẫu chuẩn.

### 2.3. Tầng 2 — Hội đồng 4 AI Agents (On-Demand)
1. **Agent 1 — Market Regime Analyst:** Đọc dữ liệu `VNINDEX`, `VN30`, VSA/Wyckoff và độ rộng thị trường để đánh giá bối cảnh tuần và mức Margin trần hợp lý.
2. **Agent 2 — Stock & Thesis Analyst:** Đọc `Watchlist`, báo cáo doanh nghiệp quý mới nhất, `Volume Profile` và tín hiệu `VSA/Wyckoff` để đề xuất ứng viên mua/bán kèm vùng giá, Stop-loss, Target.
3. **Agent 3 — Portfolio Manager, Risk & Devil's Advocate (Vận hành theo 2 chế độ độc lập):**
   - *Chế độ 1 (Định kỳ hàng tuần):* Thực hiện nghiệp vụ quản lý danh mục đa lớp (đọc `analytics.v_layer_attribution` và báo cáo tuần gồm **2 cấu phần `CORE` & `SATELLITE`**):
     - **(i) Đánh giá `CORE` (`CORE_DIAMOND10_HPG_EW`):** `core_twr` (tuần & tích lũy), so sánh với **`VNINDEX`** và shadow benchmark **`FUEVFVND`**, kiểm tra độ lệch từng mã so với mục tiêu `10%`.
     - **(ii) Đánh giá `SATELLITE`:** `sat_twr` ròng sau thuế, phí và lãi Margin, đóng góp tỷ trọng (`w_sat * r_sat`), **`satellite_value_add_twr = total_twr - core_twr`**, kiểm tra tuân thủ `40:60`, và chỉ áp trần `10%`/mã + `RISK_OFF` (`bank = 0%`) lên `SATELLITE`.
     - Soạn **Báo cáo Tổng hợp Kết quả Đầu tư Tuần** (gồm Max Drawdown, Alpha/Beta toàn quỹ so với `VNINDEX`).
   - *Chế độ 2 (Khi có đề xuất giao dịch):* Đóng vai **Devil's Advocate**, phản biện độc lập lập luận của Agent 1 & 2 và kiểm tra tuân thủ cứng toàn bộ luật quỹ.
4. **Agent 4 — Decision Memo Synthesizer:** Tổng hợp cả **luận điểm ủng hộ** (Agent 1, 2) và **luận điểm phản biện** (Agent 3) thành **Bản Ghi nhớ Quyết định** kèm khối lượng lệnh tính sẵn (`3%–5%` NAV) trình Chủ đầu tư.

---

## 3. Ma trận Phân quyền (RACI)

*(R: Thực hiện | A: Phê duyệt cuối cùng | C: Tham vấn / Phản biện | I: Nhận thông báo)*

| Hoạt động chính | Fund Principal | Tầng 1 (Code) | Agent 1 & 2 | Agent 3 | Agent 4 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Thu thập dữ liệu & Tính chỉ số / NAV | I | **R / A** | - | - | - |
| Soạn thảo Báo cáo Tuần tự động (Số liệu) | I | **R** | - | - | - |
| Đánh giá Kết quả Đầu tư Tuần (Toàn quỹ, `CORE` vs `VNINDEX`/`FUEVFVND`, `SATELLITE` Value-Add) | **A** | C (cung cấp số) | - | **R** | - |
| Cập nhật Báo cáo Doanh nghiệp & `Watchlist` Quý | **A** | C (BCTC & VP) | **R** | C | - |
| Phân tích & Đề xuất Lệnh Giao dịch | **A** | C (dữ liệu) | **R** | **C (Phản biện)** | **R (Tổng hợp)** |
| Thực thi Lệnh (`fund trade`) & Quản lý Tiền mặt | **R / A** | I (ghi sổ) | - | - | - |
| Tái cân bằng Danh mục (Mỗi 4 tuần) | **A** | **R (đo tỷ trọng)** | - | **C** | I |
