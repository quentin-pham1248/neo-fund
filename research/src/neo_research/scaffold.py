"""Scaffold a new scientific quantitative study under research/studies/."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import shutil


def _research_root() -> Path:
    return Path(__file__).resolve().parents[2]


def create_study(study_slug: str, title: str) -> Path:
    """Create a new study directory populated with scientific templates."""
    root = _research_root()
    studies_dir = root / "studies"
    templates_dir = root / "templates"
    target_dir = studies_dir / study_slug

    if target_dir.exists():
        raise FileExistsError(f"Study directory already exists: {target_dir}")

    target_dir.mkdir(parents=True, exist_ok=False)
    today = date.today().isoformat()

    readme_content = f"""# {title}

- **Mã nghiên cứu:** `{study_slug}`
- **Ngày khởi tạo:** {today}
- **Trạng thái:** Đang thiết kế / Thử nghiệm

## 1. Bối cảnh & Câu hỏi nghiên cứu (Research Questions)
- **RQ1:** ...

## 2. Giả thuyết khoa học (Hypotheses)
- **$H_0$ (Giả thuyết không):** ...
- **$H_1$ (Giả thuyết đối):** ...

## 3. Dữ liệu & Phạm vi
- **Bảng Supabase sử dụng (Read-only):** `public.market_prices_daily`, ...
- **Giai đoạn mẫu:** `2021-01-01` → `{today}`
- **Rổ cổ phiếu:** `VN100` / `VN30` / ...

## 4. Phương pháp & Mô hình định lượng
- Mô tả công thức, biến độc lập, biến phụ thuộc, phương pháp kiểm định ($t$-test, Rank IC, OLS, Walk-forward...).
"""
    (target_dir / "README.md").write_text(readme_content, encoding="utf-8")

    script_tpl = templates_dir / "study_notebook_template.py"
    if script_tpl.is_file():
        shutil.copyfile(script_tpl, target_dir / "run_study.py")

    report_tpl = templates_dir / "research_report_template.md"
    if report_tpl.is_file():
        report_text = report_tpl.read_text(encoding="utf-8")
        report_text = report_text.replace("{{TITLE}}", title).replace("{{DATE}}", today).replace("{{STUDY_ID}}", study_slug)
        (target_dir / "report.md").write_text(report_text, encoding="utf-8")

    return target_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a new quantitative study in research/studies/.")
    parser.add_argument("slug", help="Study folder name, e.g. 001_momentum_vn100")
    parser.add_argument("--title", default="Nghiên cứu định lượng mới", help="Human-readable study title")
    args = parser.parse_args()

    created = create_study(args.slug, args.title)
    print(f"Created study at: {created}")


if __name__ == "__main__":
    main()
