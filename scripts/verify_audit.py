"""Independent verifier for Neo-Fund public audit JSON files.

Validates:
1. SHA-256 hash-chain integrity in performance.json (linkage + digest + metadata).
2. Holdings portfolio weights + cash_pct sum to ~100.00%.
3. Privacy hygiene: no forbidden absolute VND / share quantity keys appear.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

GENESIS_HASH = "0" * 64
FORBIDDEN_KEYS = frozenset(
    {
        "total_nav",
        "equity_value",
        "cash_balance",
        "market_value",
        "quantity",
        "total_cost",
        "avg_cost",
        "realized_pnl",
        "unrealized_pnl",
        "net_cash_flow",
        "margin_debt",
        "total_assets",
        "amount",
        "total_amount",
        "fee",
        "tax",
    }
)


def _compute_row_hash(prev_hash: str, row: dict[str, Any]) -> str:
    hashable = {k: v for k, v in row.items() if k != "hash"}
    hashable["prev_hash"] = prev_hash
    canonical = json.dumps(hashable, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _find_forbidden_keys(obj: Any, path: str = "$") -> list[str]:
    hits: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            cur_path = f"{path}.{k}"
            if k in FORBIDDEN_KEYS:
                hits.append(cur_path)
            hits.extend(_find_forbidden_keys(v, cur_path))
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            hits.extend(_find_forbidden_keys(item, f"{path}[{idx}]"))
    return hits


def verify_dir(data_dir: Path) -> list[str]:
    errors: list[str] = []

    perf_path = data_dir / "performance.json"
    hold_path = data_dir / "holdings.json"
    trade_path = data_dir / "trades.json"

    for p in (perf_path, hold_path, trade_path):
        if not p.exists():
            errors.append(f"Missing required file: {p}")
    if errors:
        return errors

    perf = json.loads(perf_path.read_text(encoding="utf-8"))
    hold = json.loads(hold_path.read_text(encoding="utf-8"))
    trades = json.loads(trade_path.read_text(encoding="utf-8"))

    # 1. Verify SHA-256 hash chain
    series = perf.get("series") or []
    metadata = perf.get("metadata") or {}
    if not series:
        errors.append("performance.json: series is empty.")
    else:
        expected_prev = GENESIS_HASH
        for idx, row in enumerate(series):
            if row.get("prev_hash") != expected_prev:
                errors.append(f"performance.json: row {idx} ({row.get('date')}) prev_hash mismatch.")
                break
            recomputed = _compute_row_hash(expected_prev, row)
            if row.get("hash") != recomputed:
                errors.append(f"performance.json: row {idx} ({row.get('date')}) SHA-256 hash mismatch.")
                break
            expected_prev = row["hash"]
        else:
            if metadata.get("verified_days") != len(series):
                errors.append(
                    f"performance.json: metadata.verified_days={metadata.get('verified_days')} != {len(series)}."
                )
            if metadata.get("latest_hash") != expected_prev:
                errors.append("performance.json: metadata.latest_hash does not match last row hash.")

    # 2. Verify holdings sum to ~100.00%
    items = hold.get("items") or []
    cash_pct = float(hold.get("cash_pct") or 0.0)
    total_pct = sum(float(i.get("weight_pct") or 0.0) for i in items) + cash_pct
    if abs(total_pct - 100.0) > 0.15:
        errors.append(f"holdings.json: weights + cash_pct = {total_pct:.2f}% (expected ~100.00%).")

    # 3. Verify privacy hygiene across all files
    for name, payload in (("performance.json", perf), ("holdings.json", hold), ("trades.json", trades)):
        hits = _find_forbidden_keys(payload)
        if hits:
            errors.append(f"{name}: forbidden privacy keys found: {', '.join(hits[:5])}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Neo-Fund public audit JSON files.")
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=Path("web/public/data"),
        help="Directory containing performance.json, holdings.json, trades.json.",
    )
    args = parser.parse_args()

    errors = verify_dir(args.data_dir)
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    perf = json.loads((args.data_dir / "performance.json").read_text(encoding="utf-8"))
    hold = json.loads((args.data_dir / "holdings.json").read_text(encoding="utf-8"))
    total_pct = sum(float(i.get("weight_pct") or 0.0) for i in hold.get("items") or []) + float(
        hold.get("cash_pct") or 0.0
    )
    meta = perf.get("metadata") or {}
    print(
        f"[PASS] Audit verified for {args.data_dir} | "
        f"verified_days={meta.get('verified_days')} | "
        f"holdings_plus_cash={total_pct:.2f}% | "
        f"latest_hash={str(meta.get('latest_hash'))[:16]}..."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
