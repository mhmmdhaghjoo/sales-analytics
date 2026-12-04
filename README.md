# Marketing analytics in Python

Three questions a marketing team actually asks, answered with Python on two public data sets:

1. **Who are our customers, and which ones carry the business?** Cleaning, cohort retention, RFM segmentation with k-means.
2. **Who will buy next season, and how much?** Regression and classification with statsmodels and scikit-learn, compared against simple rules.
3. **Whom should the call centre phone, and how many calls are worth it?** A campaign response model, tested the way it would be used: trained on old calls, judged on new ones.

**Tools:** pandas · matplotlib · seaborn · statsmodels · scikit-learn · pytest

![Customer segments](reports/figures/segments.png)

## Key findings
| Question | Finding |
|---|---|
| Who carries the business? | **One customer in five brings 73 % of revenue** (the "loyal high-value" segment). A third of all customers bought once and never came back. |
| Is revenue seasonal? | **Sep–Nov brings 37 % of the year's revenue.** Shops stock up for Christmas, so campaigns must be ready by August. |
| Who will spend next season? | **Ranking by past revenue is as good as a model**: the top 20 % cover 78–79 % of next-season revenue either way. No model needed for this list. |
| Who will come back? | **Here the models win.** Recency and order frequency separate returning from lost customers better than revenue does (ROC-AUC 0.79 vs 0.75). |
| Whom to call? | **A previous "yes" multiplies the odds about six times; every extra call lowers them.** Interest rates move the response rate more than anything about the customer. |
| Which model to trust? | **The simplest one.** On a random split, gradient boosting looks best (ROC-AUC 0.80). On the newest calls it drops to 0.64, while the logistic regression holds at 0.75. |

The full write-up for managers is in [reports/findings.md](reports/findings.md).

| Will they come back? Model vs simple rule | A fair test changes the winner |
|---|---|
| ![Gains chart](reports/figures/value_gains.png) | ![Model test](reports/figures/campaign_model_test.png) |

![Call list length](reports/figures/campaign_gains_profit.png)

## The notebooks
| Notebook | What it shows |
|---|---|
| [01_customer_segments](notebooks/01_customer_segments.ipynb) | Logged cleaning rules (1.07 M → 0.78 M rows), seasonality, cohort retention heatmap, RFM + k-means with elbow and silhouette, a segment action table |
| [02_customer_value](notebooks/02_customer_value.ipynb) | Time-based split, log–log OLS with robust errors and residual checks, logistic regression with odds ratios, gradient boosting, a comparison against baseline rules |
| [03_campaign_response](notebooks/03_campaign_response.ipynb) | Leakage removed (`duration`), three models cross-validated, then a time-ordered test, permutation importance, gains table, profit curve under stated assumptions |

The notebooks are saved with their outputs, so GitHub shows every table and chart without running anything.

## Decisions worth pointing out
- **Every cleaning rule is logged with its row count.** Anyone can see what was removed and argue with it.
- **Splits follow time where the business would.** Customer value: features before 9 June 2011, target after. Campaign: train on older calls, test on the newest.
- **Models are compared with simple rules.** When a rule is as good (ranking by past revenue), the notebook says so.
- **`duration` is dropped from the campaign model.** It is only known after a call, so it can't decide who gets one.
- **Assumed costs are labelled as assumptions.** The profit curve shows the method, not the bank's real numbers.

## Run it
With Anaconda:
```powershell
conda env create -f environment.yml
conda activate marketing-analytics
```
Or with plain Python 3.12:
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then:
```powershell
python data/get_data.py        # downloads both data sets and checks their SHA-256
pytest -q                      # tests for the cleaning and targeting helpers
jupyter lab notebooks
```
The first run of notebook 1 reads the 45 MB Excel file (about a minute) and caches it as parquet.

## Repository layout
| Path | Content |
|---|---|
| `data/get_data.py` | Download and checksum of both data sets (raw files are not in Git) |
| `src/marketing/` | Cleaning, RFM, value split, gains and profit helpers, chart style |
| `notebooks/` | The three analyses, saved with outputs |
| `reports/` | Findings for managers, figures |
| `tests/` | pytest tests for the helpers |

## Data and credits
Both data sets are from the UCI Machine Learning Repository and are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
- Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D
- Moro, S., Rita, P., & Cortez, P. (2014). *Bank Marketing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306

The analysis and code are my own. The data is used as published; the cleaning steps are in `src/marketing/retail.py` and notebook 1.
