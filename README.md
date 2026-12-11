# OpenFinAnalytics

An early-stage educational finance toolkit for banking and valuation analysis, initiated for Vikrant Rajurkar, an MBA FinTech student with a BBA-CA programming background. Initial implementation prepared with AI assistance. No adoption or contribution history is claimed.

## Features
- Gross and net NPA ratios, ROA and ROE
- Period-on-period growth
- Discounted cash flow with Gordon growth terminal value
- Annualized sample volatility

Python 3.9+; no external dependencies. Run `python -m unittest discover -s tests -v` from the repository root. Ratios are decimals (0.05 = 5%). Use consistent currency and reporting periods. DCF assumes year-end cash flows and perpetual growth below the discount rate. All examples are synthetic; not investment advice.

```python
from finance import bank_metrics
print(bank_metrics(100, 5, 95, 2, 10, 200, 50))
```

Open `docs/index.html` for browser calculators covering GNPA, NNPA, ROA, ROE, growth, DCF and volatility. See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution instructions. Licensed under MIT.

Run browser calculation tests with `node --test tests/finance.test.js` (Node 22). Negative equity is supported but requires careful interpretation of ROE; NPA amounts must be nonnegative and cannot exceed their respective advances. Conventional growth from a negative base can be misleading.

## User guide and browser testing
See [USER_GUIDE.md](USER_GUIDE.md) for usage, examples, limitations and local browser smoke-test instructions. GitHub Actions runs Chromium smoke checks and captures a dashboard screenshot as a workflow artifact when successful.
