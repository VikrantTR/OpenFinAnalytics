"""Educational financial calculations. Ratios and rates use decimal units."""
from math import isfinite
from statistics import stdev

def ratio(numerator, denominator):
    if not all(isfinite(x) for x in (numerator, denominator)) or denominator == 0:
        raise ValueError('Finite values and nonzero denominator required')
    return numerator / denominator

def bank_metrics(advances, gross_npa, net_advances, net_npa, profit, average_assets, average_equity):
    return {'GNPA ratio': ratio(gross_npa, advances), 'NNPA ratio': ratio(net_npa, net_advances), 'ROA': ratio(profit, average_assets), 'ROE': ratio(profit, average_equity)}

def growth(current, previous):
    return ratio(current - previous, previous)

def dcf(cashflows, discount_rate, terminal_growth):
    if not cashflows or not all(isfinite(x) for x in [*cashflows, discount_rate, terminal_growth]) or discount_rate <= terminal_growth or terminal_growth <= -1:
        raise ValueError('Require cash flows and discount rate > terminal growth > -1')
    n = len(cashflows)
    terminal = cashflows[-1] * (1 + terminal_growth) / (discount_rate - terminal_growth)
    return sum(cf / (1 + discount_rate)**t for t, cf in enumerate(cashflows, 1)) + terminal / (1 + discount_rate)**n

def volatility(returns, periods=252):
    if len(returns) < 2 or periods <= 0 or not all(isfinite(x) for x in returns):
        raise ValueError('Require at least two finite returns and positive periods')
    return stdev(returns) * periods**0.5
