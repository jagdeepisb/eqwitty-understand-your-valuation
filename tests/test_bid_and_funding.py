from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from tools.operating_case import calculate

ROOT = Path(__file__).resolve().parents[1]
CASE = json.loads((ROOT / 'examples/operating-input.json').read_text())


class BidAndFunding(unittest.TestCase):
    def test_price_test_as_cli_with_unknown_debt(self):
        record = {**CASE, 'funded_debt': None, 'offered_operating_ev': 1500}
        p = subprocess.run([sys.executable,str(ROOT/'tools/operating_case.py')],
                           input=json.dumps(record),text=True,capture_output=True,check=True)
        out = json.loads(p.stdout)
        self.assertIsNone(out['aggregate_equity'])
        self.assertEqual(out['bridge_status'],'incomplete')
        req = out['price_test']
        self.assertEqual(req['status'],'conditional_single_driver')
        self.assertAlmostEqual(req['implied_terminal_value'],1639)
        self.assertAlmostEqual(req['required_next_fcff'],131.12)
        self.assertAlmostEqual(req['required_next_nopat'],163.9)
        self.assertEqual((80*F(11,10)+88+F(1639,10)*(1-F(1,5))/F(8,100))/F(11,10)**2,1500)

    def test_each_rate_reprices_the_bid(self):
        # Independent two-year roll-forward, with rational rates and reference earnings.
        for percent, expected_nopat in [(9,F(1124865,8000)),(10,F(1639,10)),(11,F(1504215,8000))]:
            with self.subTest(percent=percent):
                factor=1+F(percent,100)
                terminal=1500*factor**2-80*factor-88
                self.assertEqual(terminal*F(percent-2,100)/F(4,5),expected_nopat)
                result=calculate({**CASE,'wacc':percent/100,'offered_operating_ev':1500})['price_test']
                self.assertAlmostEqual(result['required_next_nopat'],float(expected_nopat))
                self.assertAlmostEqual(result['forward_check_operating_ev'],1500)
        result=calculate({**CASE,'offered_operating_ev':0})['price_test']
        self.assertIsNone(result['forward_check_operating_ev'])

    def test_bid_at_base_reproduces_terminal_profit(self):
        bid = calculate(CASE)['operating_ev']
        req = calculate({**CASE,'offered_operating_ev':bid})['price_test']
        self.assertAlmostEqual(req['required_next_nopat'],132*1.02)

    def test_unknown_and_zero_are_distinct(self):
        for field in ('funded_debt','surplus_cash'):
            record = CASE.copy()
            del record[field]
            self.assertIsNone(calculate(record)['aggregate_equity'])
            record[field] = 0
            self.assertIsNotNone(calculate(record)['aggregate_equity'])
        with self.assertRaises(ValueError):
            calculate({**CASE,'funded_debt':None,'surplus_cash':-1})

    def test_implied_profit_unidentifiable_or_incompatible(self):
        case = {**CASE,'incremental_roic':CASE['stable_growth']}
        for bid,status in [(calculate(case)['operating_ev'],'no_unique_nopat'),
                           (1500,'incompatible_with_full_reinvestment')]:
            result = calculate({**case,'offered_operating_ev':bid})['price_test']
            self.assertEqual(result['status'],status)
            self.assertIsNone(result['required_next_nopat'])
        result = calculate({**CASE,'offered_operating_ev':100})['price_test']
        self.assertEqual(result['status'],'incompatible_with_positive_terminal_profit')
        self.assertIsNone(result['required_next_nopat'])

    def test_reject_invalid_offer_and_nonfinite_result(self):
        for v in (True,-1,'1500',None,float('inf')):
            with self.subTest(v=v), self.assertRaises(ValueError):
                calculate({**CASE,'offered_operating_ev':v})
        with self.assertRaises(ValueError):
            calculate({**CASE,'offered_operating_ev':1.79e308})
        invalid=deepcopy(CASE)
        invalid['years'][0].update(ebit=1.79e308, depreciation=1.79e308)
        with self.assertRaises(ValueError):
            calculate(invalid)

    def test_leap_day_year_ends_and_explicit_anniversary(self):
        record=deepcopy(CASE)
        record['as_of']='2028-02-29'
        for year,end in zip(record['years'],('2029-02-28','2030-02-28')):
            year['end']=end
        self.assertAlmostEqual(calculate(record)['operating_ev'],calculate(CASE)['operating_ev'])
        record['as_of']='2027-02-28'
        record['years'][1]['end']='2029-02-28'
        record['years'][0]['end']='2028-02-29'
        self.assertEqual(calculate(record)['forecast'][0]['end'],'2028-02-29')
        record['years'][0]['end']='2028-02-28'
        with self.assertRaises(ValueError):
            calculate(record)
        record['year_end_convention']='anniversary'
        self.assertEqual(calculate(record)['forecast'][0]['end'],'2028-02-28')

    def test_funding_path_pool_and_intraweek_need(self):
        def path(financing):
            cash = 92
            balances=[]
            for received,used,added in zip((6,4,88),(52,54,20),financing):
                cash += received-used+added
                balances.append(cash)
            return balances
        self.assertEqual(path([0,0,0]),[46,-4,64])
        self.assertEqual(path([0,0,40]),[46,-4,104])
        self.assertEqual(path([0,96,0]),[46,92,160])
        self.assertEqual(28-(46-54),36)
        self.assertEqual(28-(-4-20),52)
        investor = F(96,480)
        total = 680/(1-investor-F(12,100))
        self.assertEqual((total*investor,total*F(12,100),total),(200,120,1000))
        self.assertEqual(200*384/(680+120),96)
        self.assertEqual(F(680,880),F(17,22))  # issued count, separate from FD

    def test_sale_waterfall_and_price_indifference(self):
        equity = 970+35-140+(74-90)
        close = equity-9-70
        self.assertEqual((equity,equity-9,close),(849,840,770))
        self.assertEqual((850-close)*F(11,10),88)
        for release,earn in [(0,88),(70,18)]:
            self.assertEqual(close+(release+earn)/F(11,10),850)
        self.assertEqual(close+220/F(11,10),970)

    def test_calibration_changes_reconcile(self):
        entry=F(1800,450)
        new=entry*(1-F(15,100))
        operating=500*new
        self.assertEqual((500-450)*entry + 500*(new-entry),operating-1800)
        self.assertEqual((operating,operating+150-390),(1700,1460))
