"""CLI to export privacy-preserving, hash-chained audit JSONs for Neo-Fund."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

_SRC_DIR = str(Path(__file__).resolve().parent.parent / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

from fund.audit_exporter import export_from_supabase, export_mock


def main() -> int:
    parser = argparse.ArgumentParser(description="Export public audit JSON data for Neo-Fund.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("web/public/data"),
        help="Destination directory for performance.json, holdings.json, trades.json.",
    )
    parser.add_argument(
        "--mock",
        action="store_true",
        help="Generate deterministic sample JSONs instead of querying Supabase.",
    )
    parser.add_argument(
        "--days",
        type=int,
        default=90,
        help="Number of trading days to generate in --mock mode (default: 90).",
    )
    args = parser.parse_args()

    try:
        if args.mock:
            summary = export_mock(args.output_dir, days=args.days)
        else:
            summary = export_from_supabase(args.output_dir)
    except Exception as exc:
        print(f"[ERROR] Export failed: {exc}", file=sys.stderr)
        return 1

    print(
        f"[OK] Exported ({summary['mode']}) -> {args.output_dir} | "
        f"days={summary['days']} holdings={summary['holdings']} trades={summary['trades']} | "
        f"latest_hash={summary['latest_hash'][:16]}..."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
