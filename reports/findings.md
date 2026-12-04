# Findings for the marketing team

A one-page summary of the three notebooks. The numbers come from the public data sets described in the README.

## 1. Customers: few carry the business
- After cleaning, there are 5,852 identified customers and £17.1 M revenue over two years.
- **The loyal high-value segment is 20 % of customers and 73 % of revenue.** The typical one has placed 13 orders and last ordered about two weeks ago.
- **25 % are slipping away:** regular buyers with no order for about half a year. They still hold 17 % of revenue, which makes them the best target for a win-back mail before the season.
- **34 % bought once, more than a year ago,** and bring 4 % of revenue. Only the cheapest channels should reach them.
- **Sep–Nov brings 37 % of the year's revenue.** Customers whose first order was a Christmas order rarely come back.

**Action:** plan the autumn campaign by August. Use account care for the loyal group, win-back for the slipping group, and onboarding for recent first buyers.

## 2. Next season: rules for value, models for churn
- **Top-spender list:** sorting by past revenue already covers 79 % of next-season revenue with the top 20 % of customers. The models are no better, so keep the simple rule.
- **Win-back list:** to find who will **not** come back, use the model. It ranks returning customers better (ROC-AUC 0.79 vs 0.75), mainly through days since last order and number of orders.
- **Individual £ forecasts are rough** (average error about £780 per customer). Use them for ranking, not for budgets.

## 3. Phone campaign: whom to call and how often
- **Call first:** customers who said yes last time (65 % say yes again) and mobile numbers (15 % vs 5 % on landlines).
- **Cap the calls:** success falls with every extra call, to about 3 % after ten.
- **Watch the economy:** with the Euribor below 1 %, almost half of the calls succeeded; above 4 %, about one in twenty. Set targets per quarter.
- **Keep the model simple and retrain it.** On the newest calls, the logistic regression (ROC-AUC 0.75) beat gradient boosting (0.64), even though gradient boosting looked best on a random split.
- **List length depends on the response rate.** With assumed costs of €5 per call and €50 margin per subscriber:
  - in a low-response period, only the best-scored 6 % of customers are worth calling;
  - in a high-response period, about 80 % are.

## What this analysis can't tell you
- **Guest orders** (22 % of shop rows) have no customer ID and are not in the customer analysis.
- **Call costs and margins are assumptions.**
- **Both data sets are historical** (2008–2011). The methods transfer to new data; the exact numbers don't.
