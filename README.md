# Olist E-Commerce Analytics | Business Intelligence Portfolio

An AI-assisted portfolio rebuild of an original group training case study, using the supplied Olist Brazilian marketplace CSV data (2016–2018). This is an educational analysis, not a commercial engagement with Olist or a claim of sole authorship of the original group work.

## Dashboard
Open [index.html](index.html) after downloading it, or enable GitHub Pages from main / root to serve the interactive dashboard. Select a purchase year to explore sales, payments, fulfillment and reviews.

## Key findings (all years)
| Metric | Value |
|---|---:|
| Orders | 99,441 |
| Item sales (excluding freight) | R$13,591,643.70 |
| Recorded payments | R$16,008,872.12 |
| Mean payment per paid order | R$160.99 |
| Delivered status | 97.02% |
| Mean valid delivery duration | 12.56 days |
| Late deliveries | 6.77% |
| Latest review mean | 4.09/5 |

## Methodology
Orders are the primary grain. Aggregate payment and item facts separately by order before joining. Use the latest review by answer timestamp per order. Delivery duration is elapsed time from purchase to customer delivery, restricted to delivered orders with nonnegative durations. Late means actual delivery calendar date exceeds estimated calendar date. Payment and item totals include all order statuses and do not represent net realized revenue. Year filters refer to purchase year; boundary years are incomplete. Category sales use item grain. Payment method five-star counts are distinct orders per method and may overlap. Weekday totals are not normalized by number of days. São Paulo city item prices and mean order payments use different grains.

## Recommendations
Investigate seller/carrier delays; monitor promised-date performance; examine inventory availability for high-value categories; test promotions using per-day normalized metrics. Delivery and review associations are descriptive, not causal. No implemented commercial improvements are claimed.

## Reproduction
Download the [Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), install pandas, and run `python build_data.py /path/to/csv-folder --output data.js`. Open the dashboard locally. The committed HTML embeds the aggregate snapshot; to refresh it replace the `const DATA=...;` script with the generated data.js contents.

## Data and attribution
Source: Olist, Brazilian E-Commerce Public Dataset, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Aggregate adaptation is shared under the same license for noncommercial educational use. Raw customer records, reviews, original group slides and proprietary BI workbooks are excluded. Individual contribution to the original group work has not been independently established. The new dashboard and analysis were developed with AI assistance.
