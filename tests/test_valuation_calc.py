"""Unit tests for unitree_valuation_calc (zero external dependencies)."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from unitree_valuation_calc.calculator import estimate_valuation  # noqa: E402
from unitree_valuation_calc.catalog import MODEL_CATALOG  # noqa: E402
from unitree_valuation_calc.cli import main as cli_main  # noqa: E402


class TestUnitreeValuationCalc(unittest.TestCase):
    def test_catalog_contains_core_unitree_models(self) -> None:
        for slug in ("go2-air", "go2-pro", "go2-edu", "r1", "g1-basic", "g1-edu", "b2", "b2-w", "h2"):
            self.assertIn(slug, MODEL_CATALOG)

    def test_g1_edu_grade_a_valuation_and_savings(self) -> None:
        res = estimate_valuation("g1-edu", grade="A", bms_soh_pct=94.0, usage_days=45)
        self.assertEqual(res.estimated_used_cny, 172000)
        self.assertEqual(res.savings_vs_new_cny, 77000)
        self.assertEqual(res.recommendation, "BUY_USED")
        self.assertEqual(res.risk_flags, [])

    def test_short_rental_beats_buying_used(self) -> None:
        res = estimate_valuation("g1-edu", grade="A", usage_days=5)
        self.assertEqual(res.recommendation, "RENT")
        self.assertLess(res.total_rent_cny, res.estimated_used_cny)

    def test_bms_soh_below_92_applies_derate_and_risk_flag(self) -> None:
        res = estimate_valuation("go2-edu", grade="A", bms_soh_pct=84.0)
        self.assertLess(res.bms_adjustment_cny, 0)
        self.assertLess(res.estimated_used_cny, 54000)
        self.assertTrue(any("BATTERY_REJECT" in f for f in res.risk_flags))

    def test_cloud_bound_veto_returns_hold_and_nonzero_cli(self) -> None:
        res = estimate_valuation("go2-pro", grade="A", cloud_bound=True)
        self.assertEqual(res.recommendation, "HOLD_CLOUD_LOCKED")
        rc = cli_main(["estimate", "--model", "go2-pro", "--cloud-bound", "--format", "json"])
        self.assertEqual(rc, 1)

    def test_consumer_trim_flags_sdk2_lock_when_edu_required(self) -> None:
        res = estimate_valuation("go2-air", require_sdk2_low_level=True)
        self.assertTrue(any("SDK2_LOCKED" in f for f in res.risk_flags))

    def test_invalid_model_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            estimate_valuation("unknown-model")

    def test_cli_list_and_estimate_exit_zero(self) -> None:
        self.assertEqual(cli_main(["list", "--format", "json"]), 0)
        self.assertEqual(cli_main(["estimate", "--model", "r1", "--grade", "S", "--usage-days", "20"]), 0)


if __name__ == "__main__":
    unittest.main()
