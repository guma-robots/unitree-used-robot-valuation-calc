"""CLI entry point for unitree-used-robot-valuation-calc."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from .calculator import ValuationResult, estimate_valuation
from .catalog import MODEL_CATALOG


def format_text(res: ValuationResult) -> str:
    lines = [
        f"Unitree Valuation & Rent-vs-Buy Estimate [{res.recommendation}]",
        f"  Model            : {res.model_name} ({res.model_slug}) | Grade {res.grade}",
        f"  New MSRP         : CNY {res.msrp_cny:,}",
        f"  Used Estimate    : CNY {res.estimated_used_cny:,} (save CNY {res.savings_vs_new_cny:,} / {res.savings_pct:.1f}%)",
        f"  BMS SOH Adjust   : {res.bms_soh_pct:.1f}% -> {res.bms_adjustment_cny:+,} CNY",
        f"  SDK2 Low-Level   : {'YES (EDU/Industrial)' if res.sdk2_low_level else 'NO (Consumer Trim)'}",
        f"  Rent Benchmark   : CNY {res.daily_rent_cny:,}/day x {res.usage_days}d = CNY {res.total_rent_cny:,}",
        f"  Break-Even Days  : {res.break_even_days_used}d (Used) vs {res.break_even_days_new}d (New)",
    ]
    for rf in res.risk_flags:
        lines.append(f"  [RISK] {rf}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="unitree-valuation-calc",
        description="2026 Unitree pre-owned residual valuation & rent-vs-buy break-even calculator.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List supported Unitree models and baseline ranges.")
    p_list.add_argument("--format", choices=("text", "json"), default="text")

    p_est = sub.add_parser("estimate", help="Calculate used valuation and rent-vs-buy break-even.")
    p_est.add_argument("--model", required=True, help="Model slug (go2-air, go2-pro, go2-edu, r1, g1-basic, g1-edu, b2, b2-w, h2)")
    p_est.add_argument("--grade", default="A", choices=("S", "A", "B", "C"))
    p_est.add_argument("--bms-soh", type=float, default=95.0)
    p_est.add_argument("--cloud-bound", action="store_true")
    p_est.add_argument("--require-sdk2", action="store_true")
    p_est.add_argument("--daily-rent", type=int, default=None)
    p_est.add_argument("--usage-days", type=int, default=30)
    p_est.add_argument("--format", choices=("text", "json"), default="text")

    args = parser.parse_args(argv)

    if args.cmd == "list":
        rows = [
            {
                "slug": s.slug,
                "name": s.name,
                "msrp_cny": s.msrp_cny,
                "used_low_cny": s.used_low_cny,
                "used_median_cny": s.used_median_cny,
                "used_high_cny": s.used_high_cny,
                "sdk2_low_level": s.sdk2_low_level,
            }
            for s in MODEL_CATALOG.values()
        ]
        if args.format == "json":
            print(json.dumps(rows, indent=2))
        else:
            for r in rows:
                print(
                    f"{r['slug']:10s} | {r['name']:28s} | New CNY {r['msrp_cny']:>7,} | "
                    f"Used CNY {r['used_low_cny']:>7,}..{r['used_high_cny']:>7,} | SDK2={r['sdk2_low_level']}"
                )
        return 0

    try:
        res = estimate_valuation(
            model_slug=args.model,
            grade=args.grade,
            bms_soh_pct=args.bms_soh,
            cloud_bound=args.cloud_bound,
            daily_rent_cny=args.daily_rent,
            usage_days=args.usage_days,
            require_sdk2_low_level=args.require_sdk2,
        )
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(res.to_dict(), indent=2, ensure_ascii=False))
    else:
        print(format_text(res))

    return 1 if res.cloud_bound else 0


if __name__ == "__main__":
    sys.exit(main())
