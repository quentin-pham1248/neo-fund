# DOC-07: Hướng dẫn Quy trình Phân tích, Phản biện & Soạn thảo Decision Memo (`RPT-D01`)

> **Phạm vi áp dụng:** Mọi đề xuất giao dịch trình Chủ đầu tư phê duyệt, lưu tại `reports/decisions/YYYY-MM-DD_<SYMBOL>_<SLEEVE>_Decision_Memo.md`.
> **Báo cáo mẫu chuẩn:** `reports/decisions/2026-12-29_HPG_CORE_Decision_Memo.md`.
> **Ngày ban hành:** `2026-12-29`

---

## 1. Quy trình Hội đồng `/swarm` (2 Vòng Phân tích & Phản biện)

Khi Chủ đầu tư yêu cầu đánh giá mua/bán một mã cổ phiếu (hoặc cả rổ `CORE`), triển khai `/swarm` theo đúng mô hình **Tầng 2** (`DOC-02`):

```text
[Bước 1 — Song song]  Agent 1 (market-analyst)  +  Agent 2 (hpg/stock-analyst)
                                      │
                                      ▼
[Bước 2 — Phản biện]  Agent 3 (risk-critic / Devil's Advocate)
                      • Kiểm toán Pre-Trade Gate (SOP-04 & DOC-01)
                      • Nêu Bear Case độc lập & đặt 2–3 câu hỏi chất vấn định lượng
                                      │
                                      ▼
[Bước 3 — Vòng 2]     Agent 1 & Agent 2 phản hồi bằng số liệu (chấp nhận / bảo vệ / stress test)
                      → Agent 3 chốt kết luận thống nhất & rủi ro còn mở
                                      │
                                      ▼
[Bước 4 — Soạn thảo]  Agent 4 (memo-writer) — DUY NHẤT ghi file Decision Memo (.md)
                                      │
                                      ▼
[Bước 5 — Kiểm chứng] verifier (read-only) — đối chiếu Supabase, quy chế CORE/SAT, độ sạch báo cáo
                      → Đạt chuẩn mới trình Chủ đầu tư (Human-in-the-Loop)
```

### Phân vai bắt buộc

| Vai trò (`name`) | Nhiệm vụ chính | Đầu ra / Bàn giao |
| :--- | :--- | :--- |
| **`market-analyst`** | Đọc `weekly` report mới nhất + các `daily` report trong tuần; đánh giá xu hướng, `FUEVFVND`, tác động `Market Regime` đến `CORE`/`SATELLITE` | Đăng board, tag `@risk-critic` |
| **`stock-analyst`** | Đọc `reports/theses/<SYMBOL>.md` (nền cơ bản quý) **kết hợp** truy vấn dữ liệu phiên mới nhất từ Supabase (`market_prices_daily`, `financial_fundamentals`, `VolumeProfileCalculator`, **`analytics.v_stock_profiles_latest`**) | Đăng board, tag `@risk-critic` |
| **`risk-critic`** | Chạy Pre-Trade Gate (`SOP-04`), phản biện độc lập (Bear Case, bẫy chu kỳ, chất lượng LN, độ lệch rổ, **rủi ro `behavioral_cluster` / `volatility_tag` / `Shift = YES`**), đặt câu hỏi chất vấn vòng 2 và chốt bàn giao | Tag `@market-analyst @stock-analyst` → sau vòng 2 tag `@memo-writer` |
| **`memo-writer`** | **Người duy nhất** tạo/sửa file `reports/decisions/YYYY-MM-DD_<SYMBOL>_<SLEEVE>_Decision_Memo.md` (tóm tắt **`Stock Profile`** 1 dòng ở Mục 1.1) | Đăng `[done]`, tag `@verifier` |
| **`verifier`** | Kiểm tra độc lập số liệu đối chiếu Supabase (bao gồm **`analytics.v_stock_profiles_latest`**), quy tắc `CORE` vs `SATELLITE`, cân bằng Bull/Bear và danh sách mục cấm trình bày | Đạt → tag `@coordinator` |

---

## 2. Yêu cầu Bắt buộc về Dữ liệu & Trình bày

### 2.1. Quy tắc Nguồn Dữ liệu (Tách lớp Chậm / Nhanh)

| Nhóm dữ liệu | Nguồn bắt buộc | Quy tắc |
| :--- | :--- | :--- |
| **Cơ bản doanh nghiệp (`ex-MI`)** | `reports/theses/<SYMBOL>.md` + `financial_fundamentals` (Supabase) | Giữ nguyên báo cáo `thesis` quý làm sổ gốc; bổ sung trực tiếp từ Supabase nếu bảng KQKD/CĐKT/LCTT kỳ gần nhất còn thiếu ô. |
| **Giá, MA, RSI, ATR, Định giá hiện tại** | **`market_prices_daily` (Supabase)** | **Bắt buộc lấy phiên đã chốt mới nhất** (ghi rõ `trade_date` và `updated_at` theo giờ `ICT`). Không lấy lại giá cũ từ `theses/*.md` nếu đã qua nhiều phiên. |
| **`Market Regime`** | `reports/weekly/*.md` mới nhất | **Không tự tính lại giữa 2 kỳ tuần.** Chỉ ghi **1 dòng lưu ý** nếu giữa kỳ có phiên biến động mạnh có khả năng làm đổi điều kiện thị trường. |
| **`Volume Profile` (4 khung)** | **`VolumeProfileCalculator(num_bins=50, value_area_pct=0.70)`** | Đủ 4 khung **`60D / 120D / 250D / 500D`** gồm **`VAL / POC / VAH / HVN / LVN`** tính tại `trade_date` mới nhất. Tuyệt đối không dùng `20 bins`. |
| **VSA & Dòng tiền khối ngoại** | `market_prices_daily` (Vietcap IQ, đơn vị **VND gốc**) | **Đủ `10` phiên gần nhất**, quy đổi `÷ 1e9` sang `tỷ VND`, hiển thị `GT khớp / Tổng GT` và `Ngoại ròng` kèm phân tích hấp thụ cung. |
| **Trạng thái danh mục quỹ** | `web/public/data/holdings.json`, `config/core_basket.json` | Ghi rõ `NAV`, tỷ trọng `CORE`/`SATELLITE`, tiền mặt, `Margin`. |

### 2.2. Quy tắc Phân tích & Bảng Số liệu

1. **KQKD hiện tại (Mục 3.1):** Tập trung so sánh các kỳ gần nhất (`Q liền trước` → `Q hiện tại` với `QoQ`, `FY gần nhất` → `TTM`, kèm `YoY` lũy kế). **Điền đầy đủ 100% các ô** (tiền & ĐTNH, nợ vay, `Net Debt`, `Net Debt/EBITDA`, `CIP`, `CFO/Capex/FCF`, lãi vay/`ICR`, `MI`).
2. **Định giá (`ex-MI`, Mục 3.2):** **Chỉ trình bày tại thị giá mới nhất** so sánh với `TB 5 năm` — không bày thêm các cột giá cũ/snapshot tuần gây nhiễu.
3. **Lưu ý quy ước Vietcap API:**
   - `statistics.ebit` / `ebitda` ở kỳ quý (`Q`) là số **TTM**, không phải số của riêng quý đó.
   - `statistics.quickRatio` khác công thức giữa kỳ `Q` và `Y` → không so sánh trực tiếp 2 kỳ này.
   - `CCC` tự tính chuẩn: `CCC = DSO + DIO - DPO` (không dùng `statistics.cashCycle`).
   - Định giá bắt buộc loại trừ lợi ích CĐTS (`ex-MI`): `EPS_TTM = SUM_4Q(isa22) / shares`, `BVPS = (bsa78 - bsa210) / shares`.
4. **Cân bằng Bull / Bear:** Mọi khuyến nghị phải có phản biện thực chất, stress test (nếu là cổ phiếu chu kỳ/lợi nhuận đột biến), và chỉ rõ những rủi ro **đã giải tỏa** vs **còn mở**.

### 2.3. Những Nội dung KHÔNG Trình bày trong Decision Memo

- **KHÔNG** đưa **lệnh CLI mẫu** (`fund cash-in`, `fund trade ...`) vào báo cáo.
- **KHÔNG** đưa mục **đối chiếu / liệt kê lỗi nội bộ của `reports/theses/<SYMBOL>.md`** (chỉ phản hồi riêng cho Chủ đầu tư khi được hỏi).
- **KHÔNG** chèn đoạn văn giải thích quy chế tuần của `Market Regime` (chỉ giữ số liệu và 1 dòng lưu ý nếu giữa kỳ có biến động mạnh).
- **KHÔNG** để lại các cụm từ quá trình/chờ đợi kiểu *"chờ kiểm chứng"*, *"khoảng trống dữ liệu"* khi đã hoàn tất.

---

## 3. Cấu trúc Khung Chuẩn (8 Mục Cố định)

```text
# BẢN GHI NHỚ QUYẾT ĐỊNH ĐẦU TƯ (DECISION MEMO)
## Đề xuất [Khởi tạo / Gia tăng / Giảm tỷ trọng / Bán] Cổ phiếu <SYMBOL> — Hợp phần <CORE|SATELLITE>

## 1. Metadata & Tóm tắt Điều hành (Executive Summary)
   ### 1.1. Thông tin Hồ sơ (Mã DM-YYYY-MM-DD-SYMBOL-SLEEVE, Ngày lập, Sleeve, Trạng thái quỹ, Regime, Người duyệt)
   ### 1.2. Tóm tắt Khuyến nghị Điều hành (MUA NGAY / MUA CHIA NHỊP / CHỜ XÁC NHẬN / KHÔNG MUA, Tỷ trọng, Margin, Mức độ tự tin)
   ### 1.3. Các Điều kiện Mở khóa Tối thiểu (nếu khuyến nghị CHỜ XÁC NHẬN)

## 2. Bối cảnh Thị trường & Đánh giá Market Regime
   ### 2.1. Bức tranh Thị trường Chung (từ weekly report + VNINDEX/FUEVFVND mới nhất)
   ### 2.2. Diễn biến Liên tiếp trong Tuần / Gần nhất
   ### 2.3. Đánh giá VSA/Wyckoff, Lưu ý biến động giữa kỳ (nếu có) & Phản biện Timing

## 3. Phân tích Cơ bản, Định giá & Kỹ thuật / Volume Profile — <SYMBOL>
   ### 3.1. Kết quả Kinh doanh Hiện tại & So sánh Kỳ gần nhất (ex-MI, Q-1 | Q | QoQ | FY-1 | TTM | Ghi chú — điền đủ ô)
   ### 3.2. Định giá (ex-MI tại giá MỚI NHẤT vs TB 5 năm), Chính sách Cổ tức & Đồng thuận Quỹ
   ### 3.3. Kỹ thuật, Volume Profile 4 Khung (50 bins, VA 70%: VAL/POC/VAH/HVN/LVN) & VSA/Khối ngoại 10 Phiên
   ### 3.4. Chân dung Nhà đầu tư & Hành vi Dòng tiền (Pure P&V — thực hiện bởi Agent 2 cùng lúc với phân tích cơ bản & kỹ thuật; phân tích định tính cấu trúc cổ đông, độ nhạy biến động, trạng thái Shift và hàm ý thực thi)

## 4. Tổng hợp Phản biện Độc lập (Devil's Advocate / Bear Case) & Kết quả Vòng 2
   ### 4.1. Luận điểm Phản biện Trọng yếu (Bear Case)
   ### 4.2. Các điểm Đã được Giải tỏa qua Tranh luận Vòng 2 & Đối chiếu Supabase
   ### 4.3. Rủi ro Còn mở (Cần Chủ đầu tư Lưu ý)

## 5. Checklist Tuân thủ Pre-Trade Gate (SOP-04 & DOC-01)
   (Phân biệt rạch ròi quy tắc CORE vs SATELLITE)

## 6. Phương án Thực thi & Quản trị Rủi ro
   ### 6.1. So sánh 3 Kịch bản (A: Riêng lẻ/ngoại lệ | B: Đồng bộ/chuẩn quy chế | C: Đứng ngoài chờ xác nhận)
   ### 6.2. Công thức Tính Khối lượng Lô chẵn HOSE & Mốc Kỹ thuật Tham chiếu

## 7. Khung Phê duyệt của Chủ đầu tư (Human-in-the-Loop Approval Box)
   (Checkbox từng phương án + xác nhận Margin / kỷ luật + Chữ ký / Ngày duyệt)

## 8. Nhật ký Hội đồng Swarm
   (Bảng vai trò, #seq tham chiếu, đóng góp chính & kết quả kiểm chứng cuối)
```

---

## 4. Checklist Kiểm chứng Cuối (`verifier`)

Trước khi báo hoàn tất cho Chủ đầu tư, `verifier` phải xác nhận đủ 6 mục:

- [ ] **Giá mới nhất:** `trade_date` và giá đóng cửa khớp Supabase mới nhất (mọi mục 1, 3.2, 3.3, 4, 5, 6.2 đều dùng **cùng 1 giá** mới nhất, không sót giá cũ).
- [ ] **KQKD đủ ô:** Bảng Mục 3.1 so sánh kỳ gần nhất và không bỏ trống các chỉ tiêu CĐKT/LCTT/`MI` có sẵn trong `financial_fundamentals`.
- [ ] **`Volume Profile` chuẩn:** Đủ 4 khung `60D / 120D / 250D / 500D` tính bằng `VolumeProfileCalculator(num_bins=50, value_area_pct=0.70)`, đủ `VAL / POC / VAH / HVN / LVN` kèm diễn giải.
- [ ] **VSA 10 phiên:** Đủ 10/10 phiên `GT khớp / Tổng GT` và `Ngoại ròng` từ Supabase (không còn `N/A`), kèm nhận xét hấp thụ cung.
- [ ] **Tuân thủ quy chế:** Phân biệt đúng `CORE` vs `SATELLITE` (trần `10%`/mã & `RISK_OFF` bank=`0%` chỉ áp cho `SATELLITE`; `HPG/mã CORE = 10% Core = 4.0% Tổng Vốn`; `Margin = 0%` khi không phải `Risk-On`).
- [ ] **`Stock Profile` (Pure P&V):** Có dòng tóm tắt `Cluster | Vol Tag | Shift` ở Mục 1.1 và phân tích **Mục 3.4** khớp với `analytics.v_stock_profiles_latest`.
- [ ] **Sạch nội dung cấm:** Không còn lệnh CLI mẫu, không có mục kiểm lỗi nội bộ `theses/*.md`, không có đoạn giải thích quy chế tuần của `Market Regime`, không sót nhãn `chờ kiểm chứng`.
