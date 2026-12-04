# Woolworths Chips Sales Analysis

## Table of contents

1. [Project context](#1-project-context)
2. [Report audience](#2-report-audience)
3. [Dataset](#3-dataset)
4. [How to run](#4-how-to-run)
5. [Reports](#5-reports)
6. [Conclusion and recommendations](#6-conclusion-and-recommendations)
7. [Appendix: other figures](#7-appendix-other-figures)

## 1. Project context

The chip category is a high-volume, low-price aisle. Revenue depends on bringing customers back often, not on a few large purchases. This project analyses a year of loyalty-card chip transactions (Jul 2018 - Jun 2019) to answer three questions:

- **What sells, and when?** Brands, pack sizes, price points and seasonality.
- **Who buys?** Sales by customer life stage and premium tier.
- **Which customers matter most, and which are slipping away?** RFM (Recency, Frequency, Monetary) scoring, eight actionable customer segments, and a K-Means cross-check.

## 2. Report audience

- **Category manager (chips):** range, pack-size and brand decisions.
- **Loyalty / CRM team:** segment-level retention and win-back campaigns.
- **Marketing:** seasonal timing and targeting (RFM segment instead of premium tier).

## 3. Dataset

| File | Rows | Description |
|---|---|---|
| `data/transactions.csv` | 264,836 | One row per product line in a transaction: date, store, loyalty card, transaction ID, product, quantity, sales |
| `data/customers.csv` | 72,637 | One row per loyalty card: `LIFESTAGE` (7 groups) and `PREMIUM_CUSTOMER` (Budget / Mainstream / Premium) |

**Cleaning steps** (in `src/main.ipynb`, section 3):
- Removed the 7 salsa dip products (300g jars). Chips with salsa or dip *flavours*, such as Smiths Crinkle Cut Tomato Salsa, are kept.
- Removed one customer's two 200-unit commercial orders.
- Converted Excel serial dates to dates.
- Dropped one exact duplicate row.
- Extracted pack size and brand, and standardised brand names (for example, `RRD` to `Red Rock Deli`).
- Joined the customer attributes.

**Final table:** 249,667 line items, 71,517 customers, 271 stores, 107 chip products.

## 4. How to run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd src && jupyter notebook main.ipynb   # run all cells
```

The notebook reads data with paths relative to `src/`, so start Jupyter from that folder. Chart style and plotting helpers are in [`src/plotting.py`](src/plotting.py). Charts are saved to `reports/figures/`, and running the notebook also writes a per-customer RFM table to `reports/customer_rfm_segments.csv`.

## 5. Reports

The full analysis, with code, is in **[`src/main.ipynb`](src/main.ipynb)**.

### 5.1 Sales over time

Chip sales are **steady all year**, at about **$5.0k a day**. Only one day is missing, 25 December 2018, when stores were closed; this is not a data error. The only clear peak is the **week before Christmas**. Sales start climbing around 18 December and reach a high of **$6,439 on 23 Dec and $6,483 on 24 Dec**, about 30% above a normal day.

![Daily sales](reports/figures/01_daily_sales.png)
![December sales](reports/figures/02_december_sales.png)

Raw monthly totals make February look weak ($142k, against $148-158k for other months), but that is only because February is shorter. **Adjusted for trading days**, every month sits between $4,759 a day (May) and $5,261 a day (December). Day of week matters even less: the best weekday (Friday, $5,074) and the worst (Thursday, $4,932) are only **2.9%** apart. Chips are an everyday staple, so promotion timing only really matters around Christmas.

![Average sales per trading day by month](reports/figures/03_monthly_avg_daily_sales.png)

### 5.2 Products: brands, pack sizes, price and flavour

**Brands.** **Kettle** leads clearly, with **21.4%** of chip sales and the highest average price per pack ($4.94). **Doritos (12.4%), Smiths (12.4%) and Pringles (9.8%)** follow. Together these four brands make up **56%** of the category. At the bottom, **Burger Rings, French Fries, Sunbites, Cheetos and CCs** each have under 1% of sales.

![Brand sales](reports/figures/05_brand_sales.png)

**Product concentration.** Sales are spread fairly evenly across the 107 products. The **top 20% of products (21) bring in only 36% of sales**, and the bottom half still brings in 22%. The best seller (Doritos Cheese Supreme 380g) has only about $39k. Range decisions should therefore be made at brand and pack-size level, not by cutting single products.

![Product concentration](reports/figures/06_product_concentration.png)

**Pack size and price.** **175g** is by far the most common pack, with 126.5k units, and **medium packs (150-199g) bring in 59% of sales** across 72 products. Small (<150g) and large (200g+) packs each bring in about 20%. The median pack price is **$3.80**, and most packs sell for $3.00-$4.60.

![Units by pack size](reports/figures/07_pack_size_units.png)

**Flavour.** Product names have no flavour field, so products were grouped into flavour families with keyword rules. Demand is spread out: **Cheese (16.1%), Salt / Salt & Vinegar (15.4%), Chilli / Spicy (13.7%) and Meat (13.5%)** lead, followed by Sour Cream / Onion (11.7%) and Original (10.5%). BBQ, gourmet, sweet and vegetable flavours are niche.

![Flavour mix](reports/figures/09_flavour_mix.png)

### 5.3 Customers: life stage and premium tier

The three biggest sales groups are **Older Families - Budget (8.7% of sales)**, **Young Singles/Couples - Mainstream (8.2%)** and **Retirees - Mainstream (8.0%)**, but for different reasons:
- **Young singles/couples and retirees** are simply *large groups of customers*.
- **Families buy more**: older and young families average about **9 packs per customer** a year, against 4-7 for other life stages.

![Sales and customers by life stage and tier](reports/figures/10_demographics_heatmap.png)

**Mainstream young and mid-age singles/couples pay more per pack.** Measured per customer, they average **$4.10 a pack against $3.66** for their Budget and Premium peers, a gap of **$0.44 (12%)**. A Welch t-test on one average price per customer confirms the gap is statistically significant (t = 38.4, p < 0.001), and the effect size is medium (Cohen's d = 0.53). This fits impulse buying: one pack at a time, with less focus on price.

![Units and price by life stage and tier](reports/figures/11_units_and_price_by_segment.png)

### 5.4 RFM analysis

Each of the 71,517 loyalty-card customers is scored on three measures, using a snapshot date of 1 Jul 2019:
- **Recency:** days since the last purchase.
- **Frequency:** number of transactions.
- **Monetary:** total chip spend.

Recency and Monetary are split into **quartiles and scored 1-4**, where 4 is best. Frequency can't be split into clean quartiles, because more than a quarter of customers bought only once. It uses fixed bands instead, so customers with the same frequency always get the same score.

| Score | Recency (days) | Frequency (transactions) | Monetary ($) |
|---|---|---|---|
| 4 (best) | 1-31 | 5-18 | 38.00-138.60 |
| 3 | 32-78 | 3-4 | 20.65-37.90 |
| 2 | 79-163 | 2 | 8.90-20.60 |
| 1 | 164-365 | 1 | 1.70-8.80 |

All three measures are right-skewed. The median customer bought chips **3 times** in the year and spent about **$21**. The key finding is that **spend is driven mainly by frequency**: customers with F=4 spend about **7.7x** as much as one-off buyers, while recency changes spend much less within the same frequency level. Chip packs are cheap, so value comes from *how often* someone buys. Recency then tells us whether that value is still active.

![Average spend by R and F score](reports/figures/13_rf_grid.png)

### 5.5 Customer segmentation

The R, F and M scores are mapped to eight segments with simple rules (see section 6.1 of the notebook):

| Segment | Customers | % customers | % revenue | Avg recency (days) | Avg frequency | Avg spend |
|---|---|---|---|---|---|---|
| Champions | 7,873 | 11.0% | 23.9% | 15 | 7.3 | $55 |
| Loyal Customers | 16,640 | 23.3% | 35.0% | 41 | 5.1 | $38 |
| Promising | 1,976 | 2.8% | 1.8% | 36 | 3.2 | $16 |
| New Customers | 9,112 | 12.7% | 5.1% | 39 | 1.5 | $10 |
| Need Attention | 1,838 | 2.6% | 1.7% | 135 | 3.0 | $17 |
| Occasional Big Spenders | 385 | 0.5% | 0.5% | 184 | 2.0 | $23 |
| At Risk | 10,463 | 14.6% | 20.7% | 133 | 4.6 | $36 |
| Lost | 23,230 | 32.5% | 11.4% | 205 | 1.3 | $9 |

![Customers vs revenue by segment](reports/figures/14_segment_customers_vs_revenue.png)

- **Revenue is concentrated:** Champions + Loyal Customers are **34% of customers but 59% of revenue**.
- **At Risk is the biggest opportunity:** **14.6% of customers and 20.7% of revenue**. They spend about the same as Loyal Customers ($36 vs $38), but their last purchase was about **4.4 months** ago on average.
- **Lost is the largest segment (32.5%)** but brings in only 11% of revenue, at $9 per customer.
- **New Customers (12.7%)** are recent but light buyers ($10). Their value depends on getting them to come back.
- **Occasional Big Spenders** made only one or two purchases, but large ones (mostly big packs), and not recently.

**Who is in each segment?** Each segment is compared with the customer base as an index, where **100 means average**:
- **Champions are mainly families**: older families (index 198) and young families (185). Young singles/couples (38) and new families (33) are rare.
- **Loyal Customers and At Risk lean towards older singles/couples and retirees.** At Risk is essentially *Loyal Customers who have gone quiet*.
- **Lost, New Customers, Promising and Need Attention over-index on young singles/couples (121-143) and new families (109-134).**
- **The premium tier says little about value.** Every index stays within about +/-12 of 100, and Champions actually lean *Budget* (112).

![Life stage index by segment](reports/figures/16_segment_lifestage_index.png)

**What does each segment buy?**
- **Champions and Loyal Customers buy the same brands and flavours as the average customer** (indices close to 100). They are valuable because they buy often, not because they buy premium products.
- **Occasional Big Spenders** is the one segment with a distinct basket. **45% of their units are large packs**, they pay the most per pack ($5.24), and they over-index on Doritos (207), Kettle (172) and Smiths (157), and on Cheese and Original flavours. These look like occasional "party pack" shoppers.
- **Promising** customers buy the cheapest packs ($3.22) and lean towards Red Rock Deli, Grain Waves, Thins and Smiths.
- **New Customers and Lost** buy fewer packs per trip (about 1.7, against 2.0 for Champions).

![Brand affinity by segment](reports/figures/18_segment_brand_index.png)

### 5.6 Cross-check with K-Means

To test the hand-made rules, customers were also clustered with **K-Means on log-scaled, standardised R, F and M values**. k = 2 gives the best silhouette score (0.47), but that only splits regular buyers from occasional ones. Scores from k = 3 to 6 are flat (about 0.36-0.37), so **k = 4** was chosen because it is the easiest to interpret:

| Cluster | % customers | Avg recency (days) | Avg frequency | Avg spend |
|---|---|---|---|---|
| Frequent high spenders | 26.1% | 58 | 6.4 | $48 |
| Recent regulars | 14.3% | 10 | 4.5 | $33 |
| Fading occasional buyers | 29.3% | 122 | 2.7 | $21 |
| Lapsed one-offs | 30.3% | 182 | 1.1 | $7 |

![RFM segment vs K-Means cluster](reports/figures/21_segment_vs_cluster.png)

The two methods **agree at the extremes**:
- **Champions** fall entirely in the two engaged clusters, and **84% of Loyal Customers** do too.
- **74% of Lost** customers are *Lapsed one-offs*.

They differ in the middle: **At Risk** splits 43/57 between *Frequent high spenders* and *Fading occasional buyers*. The rule-based segments are kept for the recommendations because they give finer detail and are easy to act on.

## 6. Conclusion and recommendations

**Key findings**
- Sales are flat across the year (about $5.0k a day). Every month and every weekday is within a few percent of the others. The only real peak is the week before Christmas, and stores are closed on 25 December.
- **Kettle** leads with 21% of chip sales, followed by Doritos, Smiths and Pringles. Together these four brands make up more than half of the category. Medium packs (150-199g, mainly 175g) bring in 59% of sales. Sales are only moderately concentrated across products: the top 20% of products bring in 36% of sales.
- Flavour demand is spread out: Cheese, Salt / Salt & Vinegar, Chilli and Meat together make up about 59% of units.
- Older families (Budget), young singles/couples (Mainstream) and retirees (Mainstream) bring in the most sales. Families buy the most packs per customer. Mainstream young and mid-age singles/couples pay about 12% more per pack (Welch t-test, p < 0.001, Cohen's d = 0.53).
- **Customer value is driven by frequency.** Champions + Loyal Customers are **34% of customers but 59% of revenue**.
- **At Risk** customers (14.6% of customers, **20.7% of revenue**) were once regular buyers but have not purchased for about 4.4 months on average.
- **Lost** is the largest segment (32.5% of customers) but brings in only 11% of revenue.
- Champions are mostly **families**. Lost and New Customers over-index on **young singles/couples and new families**.
- The premium tier is not a proxy for value: Champions actually lean Budget.

**Recommendations**
1. **Win back At Risk first.** Send personalised offers on their usual brands, triggered 60-90 days after the last purchase.
2. **Reward frequency in Champions and Loyal Customers.** Use multi-buys, points boosters and family-size bundles rather than premium upsell.
3. **Convert New Customers** with a second-purchase incentive within 30 days. Use impulse placement for young singles/couples.
4. **Keep spending on Lost customers low**, using mass channels only.
5. **Merchandising:** protect the 175g core and the top four brands, review tail brands with under 1% of sales each, and stock up and promote before Christmas.
6. **Target campaigns using RFM segments, not the premium tier.**

**Limitations:** one year of data, chips only, and the score thresholds (quartiles for R and M, fixed bands for F) are a modelling choice. A K-Means cross-check agrees with the segments at the extremes but splits At Risk differently.

## 7. Appendix: other figures

These charts are produced by the notebook but not discussed above:

| Figure | Shows |
|---|---|
| [04_day_of_week.png](reports/figures/04_day_of_week.png) | Average daily sales by day of week |
| [08_price_per_unit.png](reports/figures/08_price_per_unit.png) | Distribution of price per pack |
| [12_rfm_distributions.png](reports/figures/12_rfm_distributions.png) | Distributions of recency, frequency and spend |
| [15_segment_avg_spend.png](reports/figures/15_segment_avg_spend.png) | Average annual spend per customer by segment |
| [17_segment_tier_index.png](reports/figures/17_segment_tier_index.png) | Premium tier index by segment |
| [19_segment_flavour_index.png](reports/figures/19_segment_flavour_index.png) | Flavour affinity index by segment |
| [20_kmeans_k_selection.png](reports/figures/20_kmeans_k_selection.png) | Elbow and silhouette scores used to choose k |
