# Sales analytics in Python

**English** · [Deutsch](README.de.md) · [![tests](https://github.com/mhmmdhaghjoo/sales-analytics/actions/workflows/tests.yml/badge.svg)](https://github.com/mhmmdhaghjoo/sales-analytics/actions/workflows/tests.yml)

> Case study: [mhmmdhaghjoo.github.io/sales-analytics](https://mhmmdhaghjoo.github.io/sales-analytics/) · Author: [Mohammad Haghjoo](https://www.linkedin.com/in/mhmmdhaghjoo/) on LinkedIn

The yearly sales review of an online wholesaler, done in Python on two years of real invoice data (about one million lines):

1. **How did the year go?** Net sales, orders, order value, cancellations and countries, sales year against sales year.
2. **What drove the change?** A price-volume-mix bridge, plus ABC/XYZ analysis of the product range.
3. **Which customers carry the business?** Cohort retention and RFM segments with k-means.
4. **Who will buy in the next six months?** Regression and classification, compared with simple rules.
5. **What is the plan, and how far off was it?** Three forecast methods tested on a half-year they had not seen, then plan vs actual by month and country.

**Tools:** pandas · matplotlib · seaborn · statsmodels · scikit-learn · pytest

![Net sales bridge](reports/figures/revenue_bridge.png)

## Key findings
| Question | Finding |
|---|---|
| Did we grow? | **Net sales +1.9 %, but 7 % fewer units and 4 % fewer orders.** The growth came from bigger orders (+7 % order value) and from exports (+14 %). The UK, 84 % of sales, stood still. |
| What drove it? | **The existing range lost £1.4 M in volume. New products brought £1.9 M.** Price changes played almost no part. |
| Did cancellations rise? | **No.** The reported rate rose from 2.6 % to 3.1 %, but one order of 74,215 jars was entered and cancelled within 16 minutes. Without same-day reversals the rate fell from 1.8 % to 1.6 %. |
| Where should attention go? | **22 % of products make 80 % of sales**, and only a third of that sells steadily. Half of the range makes 5 %. |
| Who carries the business? | **One customer in five brings 73 % of revenue.** A third bought once and never came back. |
| Which plan works? | **"Same month last year" beat a trend plan and a regression** (7 % average monthly error vs 11–12 %). Extrapolating the weak spring would have planned the Christmas season too low. |
| Plan vs actual? | **Jun–Nov came in 6.6 % above plan.** September alone was 20 % above. Exports caused half of the difference while being 16 % of sales. |

The one-page summary for the sales manager is in [reports/findings.md](reports/findings.md).

| Year in KPIs | Plan vs actual |
|---|---|
| ![KPI overview](reports/figures/kpi_overview.png) | ![Plan vs actual](reports/figures/plan_variance.png) |

| ABC/XYZ of the product range | Forecast test |
|---|---|
| ![ABC XYZ](reports/figures/abc_xyz.png) | ![Forecast backtest](reports/figures/forecast_backtest.png) |

## The notebooks
| Notebook | What it shows |
|---|---|
| [01_sales_performance](notebooks/01_sales_performance.ipynb) | A sales view of the data with logged cleaning rules; KPI table and monthly KPI charts; countries; a check of the cancellation rate that changes the story |
| [02_products_and_prices](notebooks/02_products_and_prices.ipynb) | Price-volume-mix bridge (the parts add up, with a test); ABC curve; ABC/XYZ matrix with suggested handling per class |
| [03_customer_segments](notebooks/03_customer_segments.ipynb) | A stricter customer view of the data, cohort retention heatmap, RFM + k-means with elbow and silhouette, an action table per segment |
| [04_customer_value](notebooks/04_customer_value.ipynb) | Time-based split, log–log OLS with robust errors and residual checks, logistic regression with odds ratios, gradient boosting, a comparison with simple rules |
| [05_sales_forecast](notebooks/05_sales_forecast.ipynb) | Backtest of three forecast methods (seasonal naive, naive × trend, statsmodels regression on daily sales), plan vs actual by month and country, a plan for the next year with ranges from the backtest |

The notebooks are saved with their outputs, so GitHub shows every table and chart without running anything.

## Decisions worth pointing out
- **Two views of the same data.** Sales reporting keeps guest orders and cancellations (net sales = invoiced − cancelled). Customer analysis needs a customer number and drops both. Each view logs its cleaning rules with row counts.
- **A sales year runs December to November**, so each Christmas season stays in one year.
- **Numbers are checked before they are reported.** The cancellation rate looked worse; one order explained it. The new-product effect could have been re-coded old products; a description check shows that's only 1 % of it.
- **Forecasts are judged on data they did not see.** The plan is made "on 31 May" and compared with June–November. The simplest method won, and the notebook says so.
- **Bridges and variances must add up.** The price-volume-mix parts and the country variances are checked against the totals in code.

## Run it
With Anaconda:
```powershell
conda env create -f environment.yml
conda activate sales-analytics
```
Or with plain Python 3.12:
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then:
```powershell
python data/get_data.py        # downloads the data and checks its SHA-256
pytest -q                      # tests for the cleaning, KPI and forecast helpers
jupyter lab notebooks
```
The first run reads the 45 MB Excel file (about a minute) and caches it as parquet.

## Repository layout
| Path | Content |
|---|---|
| `data/get_data.py` | Download and checksum of the data set (raw files are not in Git) |
| `src/sales/` | Cleaning views, price-volume-mix, ABC/XYZ, reversal check, forecast helpers, chart style |
| `notebooks/` | The five analyses, saved with outputs |
| `reports/` | Findings for the sales manager, figures |
| `tests/` | pytest tests for the helpers |

## Data and credits
The data set is from the UCI Machine Learning Repository and is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
- Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D

The analysis and code are my own. The data is used as published; the cleaning steps are in `src/sales/retail.py` and notebooks 1 and 3.

## Licence
Code, notebooks and figures: [MIT](LICENSE). The data set is not part of this repository and keeps its own licence, CC BY 4.0 (see above).
