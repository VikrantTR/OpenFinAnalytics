import unittest
from finance import ratio, growth, dcf, volatility, bank_metrics
class FinanceTests(unittest.TestCase):
    def test_ratio(self): self.assertAlmostEqual(ratio(5,100), .05)
    def test_zero(self):
        with self.assertRaises(ValueError): ratio(1,0)
    def test_growth(self): self.assertAlmostEqual(growth(120,100), .2)
    def test_dcf(self): self.assertAlmostEqual(dcf([100], .1, 0), 1000)
    def test_invalid_dcf(self):
        with self.assertRaises(ValueError): dcf([100], .05,.05)
    def test_volatility(self): self.assertEqual(volatility([.01,.01]),0)
    def test_bank(self): self.assertAlmostEqual(bank_metrics(100,5,95,2,10,200,50)['ROA'],.05)
    def test_invalid_npa(self):
        with self.assertRaises(ValueError): bank_metrics(100,101,95,2,10,200,50)
    def test_negative_npa(self):
        with self.assertRaises(ValueError): bank_metrics(100,5,95,-2,10,200,50)
    def test_negative_equity(self):
        self.assertAlmostEqual(bank_metrics(100,5,95,2,10,200,-50)['ROE'],-.2)
    def test_invalid_periods(self):
        for p in (float('nan'),float('inf'),0):
            with self.assertRaises(ValueError): volatility([.01,.02],p)
