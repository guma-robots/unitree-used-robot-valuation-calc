"""Reference 2026 Unitree pricing and used valuation ranges (source: robotandpet.com benchmark)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class ModelSpec:
    slug: str
    name: str
    msrp_cny: int
    used_low_cny: int
    used_median_cny: int
    used_high_cny: int
    default_daily_rent_cny: int
    sdk2_low_level: bool


MODEL_CATALOG: Dict[str, ModelSpec] = {
    "go2-air": ModelSpec(
        slug="go2-air",
        name="Unitree Go2 Air",
        msrp_cny=9997,
        used_low_cny=5800,
        used_median_cny=6800,
        used_high_cny=7800,
        default_daily_rent_cny=500,
        sdk2_low_level=False,
    ),
    "go2-pro": ModelSpec(
        slug="go2-pro",
        name="Unitree Go2 Pro",
        msrp_cny=19997,
        used_low_cny=10500,
        used_median_cny=11800,
        used_high_cny=14500,
        default_daily_rent_cny=800,
        sdk2_low_level=False,
    ),
    "go2-edu": ModelSpec(
        slug="go2-edu",
        name="Unitree Go2 EDU",
        msrp_cny=78000,
        used_low_cny=46000,
        used_median_cny=54000,
        used_high_cny=62000,
        default_daily_rent_cny=2200,
        sdk2_low_level=True,
    ),
    "r1": ModelSpec(
        slug="r1",
        name="Unitree R1 (Base)",
        msrp_cny=29900,
        used_low_cny=18298,
        used_median_cny=21528,
        used_high_cny=24757,
        default_daily_rent_cny=1500,
        sdk2_low_level=False,
    ),
    "g1-basic": ModelSpec(
        slug="g1-basic",
        name="Unitree G1 (23-DoF Basic)",
        msrp_cny=85000,
        used_low_cny=56000,
        used_median_cny=62000,
        used_high_cny=71000,
        default_daily_rent_cny=3200,
        sdk2_low_level=False,
    ),
    "g1-edu": ModelSpec(
        slug="g1-edu",
        name="Unitree G1 EDU",
        msrp_cny=249000,
        used_low_cny=148000,
        used_median_cny=172000,
        used_high_cny=215000,
        default_daily_rent_cny=5500,
        sdk2_low_level=True,
    ),
    "b2": ModelSpec(
        slug="b2",
        name="Unitree B2",
        msrp_cny=299000,
        used_low_cny=208250,
        used_median_cny=245000,
        used_high_cny=281750,
        default_daily_rent_cny=6500,
        sdk2_low_level=True,
    ),
    "b2-w": ModelSpec(
        slug="b2-w",
        name="Unitree B2-W",
        msrp_cny=720000,
        used_low_cny=460000,
        used_median_cny=525000,
        used_high_cny=610000,
        default_daily_rent_cny=11000,
        sdk2_low_level=True,
    ),
    "h2": ModelSpec(
        slug="h2",
        name="Unitree H2",
        msrp_cny=169000,
        used_low_cny=103428,
        used_median_cny=121680,
        used_high_cny=139932,
        default_daily_rent_cny=8999,
        sdk2_low_level=True,
    ),
}


def get_model_spec(slug: str) -> ModelSpec:
    norm = slug.strip().lower().replace("_", "-")
    if norm not in MODEL_CATALOG:
        raise ValueError(f"Unknown Unitree model '{slug}'. Valid: {', '.join(sorted(MODEL_CATALOG))}")
    return MODEL_CATALOG[norm]
