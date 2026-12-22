"""Update sector and industry classifications in public.market_tickers."""

from __future__ import annotations

import os
from dotenv import load_dotenv
from supabase import create_client

SECTOR_MAP: dict[str, tuple[str, str]] = {
    # Ngân hàng (18)
    "ACB": ("Ngân hàng", "Ngân hàng thương mại"),
    "BID": ("Ngân hàng", "Ngân hàng thương mại"),
    "CTG": ("Ngân hàng", "Ngân hàng thương mại"),
    "EIB": ("Ngân hàng", "Ngân hàng thương mại"),
    "HDB": ("Ngân hàng", "Ngân hàng thương mại"),
    "LPB": ("Ngân hàng", "Ngân hàng thương mại"),
    "MBB": ("Ngân hàng", "Ngân hàng thương mại"),
    "MSB": ("Ngân hàng", "Ngân hàng thương mại"),
    "NAB": ("Ngân hàng", "Ngân hàng thương mại"),
    "OCB": ("Ngân hàng", "Ngân hàng thương mại"),
    "SHB": ("Ngân hàng", "Ngân hàng thương mại"),
    "SSB": ("Ngân hàng", "Ngân hàng thương mại"),
    "STB": ("Ngân hàng", "Ngân hàng thương mại"),
    "TCB": ("Ngân hàng", "Ngân hàng thương mại"),
    "TPB": ("Ngân hàng", "Ngân hàng thương mại"),
    "VCB": ("Ngân hàng", "Ngân hàng thương mại"),
    "VIB": ("Ngân hàng", "Ngân hàng thương mại"),
    "VPB": ("Ngân hàng", "Ngân hàng thương mại"),
    # Chứng khoán & Dịch vụ tài chính (13)
    "BSI": ("Chứng khoán", "Dịch vụ tài chính"),
    "CTS": ("Chứng khoán", "Dịch vụ tài chính"),
    "DSE": ("Chứng khoán", "Dịch vụ tài chính"),
    "EVF": ("Chứng khoán", "Tài chính tiêu dùng / Khác"),
    "FTS": ("Chứng khoán", "Dịch vụ tài chính"),
    "HCM": ("Chứng khoán", "Dịch vụ tài chính"),
    "SSI": ("Chứng khoán", "Dịch vụ tài chính"),
    "TCX": ("Chứng khoán", "Dịch vụ tài chính"),
    "VCI": ("Chứng khoán", "Dịch vụ tài chính"),
    "VCK": ("Chứng khoán", "Dịch vụ tài chính"),
    "VIX": ("Chứng khoán", "Dịch vụ tài chính"),
    "VND": ("Chứng khoán", "Dịch vụ tài chính"),
    "VPX": ("Chứng khoán", "Dịch vụ tài chính"),
    # Bảo hiểm (1)
    "BVH": ("Bảo hiểm", "Bảo hiểm nhân thọ & phi nhân thọ"),
    # Bất động sản (20)
    "DIG": ("Bất động sản", "Bất động sản dân dụng"),
    "DXG": ("Bất động sản", "Bất động sản dân dụng"),
    "HDG": ("Bất động sản", "Bất động sản & Năng lượng"),
    "IDC": ("Bất động sản", "Bất động sản KCN"),
    "KBC": ("Bất động sản", "Bất động sản KCN"),
    "KDH": ("Bất động sản", "Bất động sản dân dụng"),
    "KOS": ("Bất động sản", "Bất động sản dân dụng"),
    "NLG": ("Bất động sản", "Bất động sản dân dụng"),
    "NVL": ("Bất động sản", "Bất động sản dân dụng"),
    "PDR": ("Bất động sản", "Bất động sản dân dụng"),
    "SIP": ("Bất động sản", "Bất động sản KCN"),
    "SJS": ("Bất động sản", "Bất động sản dân dụng"),
    "TAL": ("Bất động sản", "Bất động sản dân dụng"),
    "TCH": ("Bất động sản", "Bất động sản & Phân phối ô tô"),
    "VGC": ("Bất động sản", "Bất động sản KCN & VLXD"),
    "VHM": ("Bất động sản", "Bất động sản dân dụng"),
    "VIC": ("Bất động sản", "Tập đoàn đa ngành / BĐS"),
    "VPI": ("Bất động sản", "Bất động sản dân dụng"),
    "VPL": ("Bất động sản", "Du lịch & Giải trí / BĐS"),
    "VRE": ("Bất động sản", "Bất động sản bán lẻ"),
    # Xây dựng & Vật liệu (8)
    "BMP": ("Xây dựng & Vật liệu", "Nhựa xây dựng"),
    "CII": ("Xây dựng & Vật liệu", "Hạ tầng giao thông"),
    "CTD": ("Xây dựng & Vật liệu", "Xây dựng dân dụng"),
    "CTR": ("Xây dựng & Vật liệu", "Hạ tầng viễn thông"),
    "HHV": ("Xây dựng & Vật liệu", "Hạ tầng giao thông"),
    "HT1": ("Xây dựng & Vật liệu", "Xi măng"),
    "PC1": ("Xây dựng & Vật liệu", "Xây lắp điện & Năng lượng"),
    "VCG": ("Xây dựng & Vật liệu", "Xây dựng & Hạ tầng"),
    # Thép & Vật liệu cơ bản (3)
    "HPG": ("Thép & Vật liệu cơ bản", "Sản xuất thép"),
    "HSG": ("Thép & Vật liệu cơ bản", "Tôn mạ & Thép"),
    "NKG": ("Thép & Vật liệu cơ bản", "Tôn mạ & Thép"),
    # Hóa chất & Cao su (4)
    "DCM": ("Hóa chất & Cao su", "Phân bón & Hóa chất"),
    "DPM": ("Hóa chất & Cao su", "Phân bón & Hóa chất"),
    "GVR": ("Hóa chất & Cao su", "Cao su & BĐS KCN"),
    "PHR": ("Hóa chất & Cao su", "Cao su & BĐS KCN"),
    # Thực phẩm, Đồ uống & Nông nghiệp (12)
    "ANV": ("Thực phẩm & Đồ uống", "Thủy sản"),
    "BAF": ("Thực phẩm & Đồ uống", "Chăn nuôi & Nông nghiệp"),
    "DBC": ("Thực phẩm & Đồ uống", "Chăn nuôi & Thực phẩm"),
    "HAG": ("Thực phẩm & Đồ uống", "Nông nghiệp"),
    "KDC": ("Thực phẩm & Đồ uống", "Thực phẩm"),
    "MCH": ("Thực phẩm & Đồ uống", "Hàng tiêu dùng nhanh"),
    "MSN": ("Thực phẩm & Đồ uống", "Tiêu dùng & Bán lẻ"),
    "PAN": ("Thực phẩm & Đồ uống", "Nông nghiệp & Thực phẩm"),
    "SAB": ("Thực phẩm & Đồ uống", "Đồ uống (Bia)"),
    "SBT": ("Thực phẩm & Đồ uống", "Đường & Nông nghiệp"),
    "VHC": ("Thực phẩm & Đồ uống", "Thủy sản"),
    "VNM": ("Thực phẩm & Đồ uống", "Sữa & Thực phẩm"),
    # Bán lẻ (4)
    "DGW": ("Bán lẻ", "Phân phối & Bán lẻ ICT"),
    "FRT": ("Bán lẻ", "Bán lẻ dược phẩm & ICT"),
    "MWG": ("Bán lẻ", "Bán lẻ điện máy & bách hóa"),
    "PNJ": ("Bán lẻ", "Trang sức & Bán lẻ"),
    # Công nghệ thông tin (2)
    "CMG": ("Công nghệ thông tin", "Phần mềm & Viễn thông"),
    "FPT": ("Công nghệ thông tin", "Phần mềm & Công nghệ"),
    # Dầu khí (4)
    "BSR": ("Dầu khí", "Lọc hóa dầu"),
    "PLX": ("Dầu khí", "Phân phối xăng dầu"),
    "PVD": ("Dầu khí", "Dịch vụ khoan dầu khí"),
    "PVT": ("Dầu khí", "Vận tải dầu khí"),
    # Tiện ích (5)
    "BWE": ("Tiện ích", "Nước sạch & Môi trường"),
    "GAS": ("Tiện ích", "Phân phối khí đốt"),
    "NT2": ("Tiện ích", "Sản xuất điện khí"),
    "POW": ("Tiện ích", "Sản xuất điện"),
    "REE": ("Tiện ích", "Điện, Nước & Cơ điện lạnh"),
    # Vận tải & Logistics (5)
    "GMD": ("Vận tải & Logistics", "Cảng biển & Logistics"),
    "HAH": ("Vận tải & Logistics", "Vận tải biển container"),
    "VJC": ("Vận tải & Logistics", "Hàng không"),
    "VSC": ("Vận tải & Logistics", "Cảng biển & Logistics"),
    "VTP": ("Vận tải & Logistics", "Chuyển phát & Logistics"),
    # Thiết bị điện & Công nghiệp (2)
    "GEE": ("Công nghiệp & Thiết bị điện", "Thiết bị điện"),
    "GEX": ("Công nghiệp & Thiết bị điện", "Thiết bị điện & Hạ tầng"),
}


def main() -> None:
    load_dotenv()
    url = os.getenv("SUPABASE_URL", "").strip()
    key = os.getenv("SUPABASE_KEY", "").strip()
    if not url or not key:
        raise SystemExit("Thiếu SUPABASE_URL hoặc SUPABASE_KEY trong .env")

    client = create_client(url, key)
    updated = 0
    for symbol, (sector, industry) in SECTOR_MAP.items():
        resp = (
            client.table("market_tickers")
            .update({"sector": sector, "industry": industry})
            .eq("symbol", symbol)
            .execute()
        )
        if resp.data:
            updated += len(resp.data)

    print(f"Đã cập nhật sector & industry cho {updated}/{len(SECTOR_MAP)} mã cổ phiếu.")


if __name__ == "__main__":
    main()
