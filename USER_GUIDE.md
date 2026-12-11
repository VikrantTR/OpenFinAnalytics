# User guide

## Start
Open https://vikranttr.github.io/OpenFinAnalytics/ or clone the repository and open docs/index.html. Python 3.9+ supports the calculation library without dependencies.

## Banking analysis
Enter gross advances, gross NPAs, net advances, net NPAs, net profit, average assets and average equity in consistent currency units and reporting periods. Click Calculate ratios. GNPA and NNPA divide their respective NPA amounts by advances; ROA and ROE divide profit by average assets and equity. For the default synthetic example, GNPA = 5%, NNPA = 2/95 = 2.11%, ROA = 5%, ROE = 20%. Negative equity warrants careful interpretation.

## Growth
Enter previous and current amounts. A change from 100 to 125 is 25%. Zero base is undefined; negative bases can be misleading.

## DCF
Enter comma-separated annual cash flows, discount rate and terminal growth in percent. Use FCFF with WACC or FCFE with cost of equity consistently. Terminal growth must be below the discount rate and above -100%. A single cash flow of 100 at 10% discount rate and zero perpetual growth gives 1,000. This is a simplified year-end perpetuity model, not a complete valuation recommendation.

## Volatility
Enter decimal periodic returns, such as 0.01,-0.02,0.015, and periods per year (252 for daily trading observations). Sample standard deviation is annualized by the square root of periods per year. Use consistent observation frequency.

## Testing and limitations
Run python -m unittest discover -s tests -v and node --test tests/finance.test.js. Browser smoke testing: install playwright==1.51.0, run python -m playwright install chromium, start python -m http.server 8000 --directory docs, then run python tests/browser_smoke.py in another terminal. No live feeds or financial advice. All example values are synthetic.
