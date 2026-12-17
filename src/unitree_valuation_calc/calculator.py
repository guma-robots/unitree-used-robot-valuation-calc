"""Deterministic used valuation & rent-vs-buy break-even calculator."""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional

from .catalog import get_model_spec


GRADE_BASE = {
    "S": "high",
    "A": "median",
    "B": "low",
    "C": "low_85",
}


@dataclass
class ValuationResult:
    model_slug: str
    model_name: str
    grade: str
    msrp_cny: int
    estimated_used_cny: int
    savings_vs_new_cny: int
    savings_pct: float
    bms_soh_pct: float
    bms_adjustment_cny: int
    cloud_bound: bool
    sdk2_low_level: bool
    daily_rent_cny: int
    usage_days: int
    total_rent_cny: int
    break_even_days_used: int
    break_even_days_new: int
    recommendation: str  # RENT | BUY_USED | HOLD_CLOUD_LOCKED
    risk_flags: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def estimate_valuation(
    model_slug: str,
    grade: str = "A",
    bms_soh_pct: float = 95.0,
    cloud_bound: bool = False,
    daily_rent_cny: Optional[int] = None,
    usage_days: int = 30,
    require_sdk2_low_level: bool = False,
) -> ValuationResult:
    """Compute pre-owned residual valuation and rent-vs-buy break-even days."""
    spec = get_model_spec(model_slug)
    g = grade.strip().upper()
    if g not in GRADE_BASE:
        raise ValueError(f"Unsupported grade '{grade}'. Expected S, A, B, or C.")
    if not (0.0 <= bms_soh_pct <= 100.0):
        raise ValueError(f"Out-of-range bms_soh_pct: {bms_soh_pct}")
    if usage_days <= 0:
        raise ValueError(f"usage_days must be positive, got {usage_days}")

    rent = spec.default_daily_rent_cny if daily_rent_cny is None else int(daily_rent_cny)
    if rent <= 0:
        raise ValueError(f"daily_rent_cny must be positive, got {rent}")

    tier = GRADE_BASE[g]
    if tier == "high":
        base_used = spec.used_high_cny
    elif tier == "median":
        base_used = spec.used_median_cny
    elif tier == "low":
        base_used = spec.used_low_cny
    else:
        base_used = int(round(spec.used_low_cny * 0.85))

    # Apply battery SOH derate when SOH < 92% (1.2% of base_used per 1% SOH deficit, capped at 20%)
    bms_adj = 0
    if bms_soh_pct < 92.0:
        deficit = min(92.0 - bms_soh_pct, 20.0)
        bms_adj = -int(round(base_used * deficit * 0.012))

    est_used = max(1000, base_used + bms_adj)
    savings = max(0, spec.msrp_cny - est_used)
    savings_pct = round((savings / spec.msrp_cny) * 100.0, 1)

    total_rent = rent * usage_days
    be_used = math.ceil(est_used / rent)
    be_new = math.ceil(spec.msrp_cny / rent)

    risks: List[str] = []
    if cloud_bound:
        risks.append("VETO: Previous owner Unitree cloud binding active; do not remit full payment before live unbind.")
    if bms_soh_pct < 85.0:
        risks.append(f"BATTERY_REJECT: SOH {bms_soh_pct:.1f}% < 85% floor; budget replacement pack before acceptance.")
    elif bms_soh_pct < 88.0:
        risks.append(f"BATTERY_DERATE: SOH {bms_soh_pct:.1f}% < 88% Grade-A threshold.")
    if require_sdk2_low_level and not spec.sdk2_low_level:
        risks.append(f"SDK2_LOCKED: {spec.name} is consumer trim without full low-level rt/lowcmd SDK2 access.")

    if cloud_bound:
        rec = "HOLD_CLOUD_LOCKED"
    elif total_rent < est_used * 0.55:
        rec = "RENT"
    else:
        rec = "BUY_USED"

    return ValuationResult(
        model_slug=spec.slug,
        model_name=spec.name,
        grade=g,
        msrp_cny=spec.msrp_cny,
        estimated_used_cny=est_used,
        savings_vs_new_cny=savings,
        savings_pct=savings_pct,
        bms_soh_pct=round(bms_soh_pct, 1),
        bms_adjustment_cny=bms_adj,
        cloud_bound=cloud_bound,
        sdk2_low_level=spec.sdk2_low_level,
        daily_rent_cny=rent,
        usage_days=usage_days,
        total_rent_cny=total_rent,
        break_even_days_used=be_used,
        break_even_days_new=be_new,
        recommendation=rec,
        risk_flags=risks,
    )
