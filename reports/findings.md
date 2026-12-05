# Findings for the sales manager

A one-page summary of the five notebooks. Sales year = December to November. All figures are net sales in pounds sterling from the public Online Retail II data (Dec 2009–Nov 2011).

## 1. The year: small growth, fewer orders
- **Net sales £9.33 M, +1.9 %.** Orders −4 %, units −7 %, average order value +7 % (bigger in 11 of 12 months).
- **Two halves:** Dec–May −4.5 % against the year before, Jun–Nov +6.6 %. September to November brings 36–38 % of the year.
- **Exports +14 %, UK flat.** Australia (+£108 k), France (+£64 k) and Germany (+£20 k) grew; Ireland lost 27 % (−£91 k).
- **Guest orders are now 15 % of sales** (11 % a year earlier). They are invisible in every customer analysis.

**Action:** find out why the UK stood still while exports grew, and why Ireland dropped.

## 2. Cancellations: not a problem, a reporting issue
- The reported cancellation rate rose from 2.6 % to 3.1 %.
- One order of 74,215 jars (£77 k) was entered and cancelled 16 minutes later. Same-day reversals like this are corrections, not lost sales.
- **Without them, the rate fell from 1.8 % to 1.6 %.** Real cancellations come almost only from account customers; ten accounts cause a quarter of them.

**Action:** report corrections and real cancellations as two separate lines.

## 3. Products: the range is ageing, new products carry growth
- **Volume of the existing range −£1.4 M; new products +£1.9 M;** dropped products −£0.7 M; customers moved to dearer items (mix +£0.5 M); prices about unchanged (−£0.1 M).
- **838 products (22 %) make 80 % of sales.** Only a third of that A-class sales sells steadily; the rest is seasonal or irregular and needs planning with sales.
- **2,079 products (53 %) make 5 % of sales,** most of them with irregular demand. Candidates for delisting or make-to-order.

**Action:** keep launching new products, plan AY/AZ items with sales before the season, review the CZ tail.

## 4. Customers: few carry the business
- **One customer in five (the loyal group) brings 73 % of revenue.** A quarter are slipping away (no order for about half a year) and still hold 17 % of revenue.
- **Next season's top spenders:** ranking by past revenue is as good as a model (top 20 % cover 79 % of next-season revenue).
- **Who will not come back:** here the model is better (ROC-AUC 0.79 vs 0.75), mainly through days since last order and number of orders.

**Action:** key-account care for the loyal group, a call from sales to the slipping group before the season.

## 5. Planning
- **Plan with "same month last year"** and adjust for known changes. In the test it was off by 7 % per month on average and 6 % on the half-year; a trend plan and a regression were both worse (11–12 %).
- **Jun–Nov 2011 came in £349 k (+6.6 %) above that plan.** September was +20 %. Half of the extra sales came from exports.
- **Plan for sales year 2012: £9.3 M,** with ±7 % as the likely monthly range and ±17 % as the outer range.

**Action:** a monthly plan-vs-actual review, with the variance split by country.

## What this analysis can't tell you
- **No costs or margins** in the data, so everything is by sales value, not profit.
- **One backtest on one half-year.** More history is needed to test proper time-series models.
- **The data is historical** (2009–2011). The methods transfer to new data; the exact numbers don't.
