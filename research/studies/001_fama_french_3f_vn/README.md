# Kiểm định Mô hình Fama-French 3 Nhân tố tại Thị trường Việt Nam (01/2021 – 11/2026)

- **Mã nghiên cứu:** `001_fama_french_3f_vn`
- **Ngày khởi tạo:** 2026-12-17
- **Trạng thái:** Đang thực nghiệm

## 1. Bối cảnh & Câu hỏi nghiên cứu (Research Questions)
- **RQ1:** Ba nhân tố $R_m - R_f$, $SMB$ (quy mô) và $HML$ (giá trị) có giải thích có ý nghĩa thống kê sự biến thiên lợi suất của các danh mục cổ phiếu phi tài chính tại Việt Nam giai đoạn 01/2021 – 11/2026 hay không?
- **RQ2:** Phần bù rủi ro quy mô ($SMB$) và giá trị ($HML$) có tồn tại và khác $0$ có ý nghĩa thống kê ($\alpha = 0.05$) hay không?
- **RQ3:** Các danh mục đầu tư phân theo Quy mô và Giá trị có tạo ra Jensen's Alpha ($\alpha_i$) khác $0$ một cách đồng thời (kiểm định GRS) sau khi đã kiểm soát 3 nhân tố Fama-French hay không?

## 2. Giả thuyết khoa học (Hypotheses)
- **$H_{0,1}$:** $\mathbb{E}[SMB] = 0$ và $\mathbb{E}[HML] = 0$ (không tồn tại phần bù quy mô / giá trị).
- **$H_{0,2}$:** $\alpha_1 = \alpha_2 = \dots = \alpha_6 = 0$ (mô hình 3 nhân tố giải thích đầy đủ lợi suất kỳ vọng của các danh mục test theo kiểm định GRS).

## 3. Dữ liệu & Phạm vi
- **Nguồn dữ liệu (Supabase Read-Only):** `public.market_tickers`, `public.market_prices_daily`, `public.financial_fundamentals`.
- **Giai đoạn giá:** `2021-01-01` → `2026-11-30`.
- **Loại trừ nhóm Tài chính & ETF:**
  - Ngân hàng (18 mã): `ACB, BID, CTG, EIB, HDB, LPB, MBB, MSB, NAB, OCB, SHB, SSB, STB, TCB, TPB, VCB, VIB, VPB`
  - Chứng khoán & Tài chính (13 mã): `BSI, CTS, DSE, EVF, FTS, HCM, SSI, TCX, VCI, VCK, VIX, VND, VPX`
  - Bảo hiểm (1 mã): `BVH`
  - ETF (1 mã): `FUEVFVND`
- **Lãi suất phi rủi ro ($R_f$):** $4.5\%/\text{năm}$ (kèm kiểm tra độ nhạy ở $3.5\%$ và $5.5\%$).

## 4. Phương pháp & Chống Look-ahead Bias
- **Tái cân bằng theo quý** (cuối tháng 3, 6, 9, 12).
- **Lùi thời gian công bố BCTC 3 tháng (3-month lag):** Vốn chủ sở hữu (`total_equity`) của quý $Q$ kết thúc tại $T_Q$ chỉ được sử dụng cho các kỳ tái cân bằng tại $T \ge T_Q + 3\text{ tháng}$ (ví dụ: BCTC Q1 kết thúc 31/03 được dùng từ kỳ tái cân bằng 30/06 trở đi).
- **Trọng số:** Value-Weighted theo vốn hóa thị trường tháng liền trước ($ME_{t-1}$).
- **Kiểm định:** OLS chuỗi thời gian với sai số chuẩn Newey-West (HAC) và kiểm định đồng thời Gibbons-Ross-Shanken (GRS F-test).
