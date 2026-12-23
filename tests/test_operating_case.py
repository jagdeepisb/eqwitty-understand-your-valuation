import json
from pathlib import Path
from fractions import Fraction as F
import subprocess
import sys
import unittest

from tools.operating_case import calculate

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "examples/operating-input.json").read_text()


def run_cli(source):
    return subprocess.run([sys.executable, str(ROOT / "tools/operating_case.py")],
                          input=source, text=True, capture_output=True)


class OperatingCase(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(SOURCE)

    def test_cli_end_to_end(self):
        proc = run_cli(SOURCE)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual([row["fcff"] for row in data["forecast"]], [80, 88])
        self.assertAlmostEqual(data["terminal_fcff"], 107.712)
        self.assertAlmostEqual(data["terminal_value_at_last_year_end"], 1346.4)
        # Roll the exact year-2 equivalent cash back in one step.
        expected = (80 * F(11, 10) + 88 + F(6732, 5)) / F(11, 10) ** 2
        self.assertAlmostEqual(data["operating_ev"], float(expected))
        self.assertAlmostEqual(data["aggregate_equity"], float(expected - 150))

    def test_sensitivities_and_contrary_reinvestment(self):
        rows = [(0.12, 0.02, 0.16, 1000.26), (0.10, 0.01, 0.16, 1247.27),
                (0.10, 0.02, 0.14, 1091.82), (0.12, 0.01, 0.14, 875.92)]
        for rate, growth, margin, expected in rows:
            with self.subTest(rate=rate, growth=growth, margin=margin):
                record = json.loads(SOURCE)
                for year, revenue in zip(record["years"], [1000, 1100]):
                    year["ebit"] = revenue * margin
                    year["operating_cash_tax"] = year["ebit"] / 4
                record.update(wacc=rate, stable_growth=growth)
                self.assertEqual(round(calculate(record)["operating_ev"], 2), expected)
        self.record["incremental_roic"] = 0.02 * 134.64 / 44
        self.assertEqual(round(calculate(self.record)["aggregate_equity"], 2), 931.82)

    def test_growth_boundary_and_inconsistent_reinvestment(self):
        for changes in ({"stable_growth": 0.1}, {"stable_growth": 0.11},
                        {"incremental_roic": 0}, {"incremental_roic": 0.01}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                calculate({**self.record, **changes})

    def test_mismatched_claim_and_unsupported_bridge(self):
        for changes in ({"method": "FCFE"}, {"discount_basis": "cost of equity"},
                        {"preferred_claim": 200}, {"funded_debt": -1}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                calculate({**self.record, **changes})

    def test_timing_and_nonfinite_inputs(self):
        for key, value in [("end", "2031-07-30"), ("end", "20310630"), ("ebit", float("nan")),
                           ("capex", True), ("capex", "65"), ("depreciation", float("inf"))]:
            with self.subTest(key=key, value=value):
                record = json.loads(SOURCE)
                record["years"][0][key] = value
                with self.assertRaises(ValueError):
                    calculate(record)

    def test_explicit_losses_and_negative_residual(self):
        self.record["years"][0].update(ebit=-60, operating_cash_tax=0)
        self.record["funded_debt"] = 2000
        result = calculate(self.record)
        self.assertEqual(result["forecast"][0]["fcff"], -100)
        self.assertLess(result["aggregate_equity"], 0)

    def test_boundaries_with_supported_economics(self):
        self.record["stable_growth"] = 0
        self.assertEqual(calculate(self.record)["terminal_fcff"], 132)
        self.record["stable_growth"] = self.record["incremental_roic"] = 0.03
        self.assertEqual(calculate(self.record)["terminal_value_at_last_year_end"], 0)

    def test_invalid_terminal_nopat_and_empty_horizon(self):
        self.record["years"][-1]["ebit"] = 40
        with self.assertRaises(ValueError):
            calculate(self.record)
        with self.assertRaises(ValueError):
            calculate({**self.record, "years": []})

    def test_cli_rejects_malformed_inputs(self):
        for source in ("{", "[]", '{"wacc":1, "wacc":2}', SOURCE.replace('"wacc": 0.10','"wacc": 1e600')):
            with self.subTest(source=source[:8]):
                proc = run_cli(source)
                self.assertEqual(proc.returncode, 2)
                self.assertEqual(proc.stdout, "")
                self.assertIn("Invalid operating case", proc.stderr)
