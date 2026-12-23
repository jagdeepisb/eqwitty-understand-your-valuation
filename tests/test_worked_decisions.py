"""Recompute the published tables and challenge examples independently of the FCFF tool."""
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "examples"


def table(document, header):
    lines = document.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("| " + header + " |"))
    rows = []
    for line in lines[start+2:]:
        if not line.startswith("|"):
            break
        rows.append([s.strip() for s in line.strip("|").split("|")])
    return rows


class WorkedDecisions(unittest.TestCase):
    def test_payout_elections_and_conservation(self):
        rows = table((ROOT / "decisions.md").read_text(), "Exit equity")
        self.assertEqual(len(rows), 3)
        for row in rows:
            pool, preference, conversion, preferred, founder = map(D, row)
            self.assertEqual(preference, min(pool, 1))
            self.assertEqual(conversion, pool / 4)
            self.assertEqual(preferred, max(preference, conversion))
            self.assertEqual(founder + preferred, pool)
        self.assertEqual(F(1) / F(1, 4), 4)

    def test_closing_share_table(self):
        rows = table((ROOT / "decisions.md").read_text(), "Holder")
        self.assertEqual(len(rows), 3)
        for holder, opening, primary, secondary, closing, stake in rows:
            start, new, transferred, end = (D(i.replace("m", "").replace("−", "-"))
                                            for i in (opening, primary, secondary, closing))
            self.assertEqual(start + new + transferred, end, holder)
            self.assertEqual(end / 4, D(stake.rstrip("%")) / 100)
        self.assertEqual(D("1") + D("0.4"), D("1.4"))

    def test_return_hurdle_time_and_dilution(self):
        stake = D("0.2") * (1 - D("0.25"))
        proceeds = 8 * stake
        moic = proceeds / D("0.4")
        self.assertEqual(moic, 3)
        text = (ROOT / "decisions.md").read_text()
        for year in (4, 6):
            self.assertIn(f"{(float(moic)**(1/year)-1)*100:.2f}%", text)
            self.assertIn(f"{D('0.4')*D('1.25')**year:.4f}m", text)

    def test_market_interval_and_same_scope_bridge(self):
        screen = (ROOT / "operating.md").read_text()
        values = [150 * F(ev, ebit) for ev, ebit in [(1440,160),(2160,216)]]
        self.assertIn(f"{int(values[0]):,}–{int(values[1]):,} operating EV", screen)
        equity = [amount + 50 - 200 for amount in values]
        self.assertIn(f"{int(equity[0]):,}–{int(equity[1]):,}", screen)

    def test_simplified_equity_return_and_reference_gates(self):
        self.assertEqual(F(48, 1) / F(12,100), 400)
        self.assertEqual(90*(1-F(4,10))/(F(10,100)-F(4,100)), 900)
        self.assertEqual(sum([210,60,30,-140,-45,-25]), 90)
        self.assertEqual(800 * 2, 1600)
        self.assertEqual([2400*100,1600*100], [240000,160000])
        self.assertEqual([2-correction for correction in [0,2,5]], [2,0,-3])
