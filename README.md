# Olist E-Commerce Analytics

## About the project

This project grew out of a group business analytics training assignment on the Brazilian Olist marketplace. The idea is simple: use order, payment and customer review data to understand how an online marketplace performs and where it could improve.

The original project covered Excel, Power BI, Tableau and MySQL. This portfolio version extends that work with Python and an interactive Streamlit dashboard. The dashboard lets readers explore the numbers by year without needing to work through the original spreadsheets.

## What the dashboard covers

- Sales trends and the best-performing product categories
- Regional sales and purchasing activity in São Paulo
- Payment methods and weekday versus weekend spending
- Delivery times, late orders and customer reviews
- Data quality and the number of records behind each metric

## Tools used

Python, pandas, Plotly and Streamlit. The original training project also used Excel, SQL, Power BI and Tableau.

## What the data shows

| Metric | All years (2016–2018) |
| --- | ---: |
| Orders | 99,441 |
| Item sales (excluding freight) | R$13,591,643.70 |
| Recorded payments | R$16,008,872.12 |
| Average payment per paid order | R$160.99 |
| Orders marked delivered | 97.02% |
| Average valid delivery time | 12.56 days |
| Late delivery rate | 6.77% |
| Average latest review score | 4.09 / 5 |

Health and beauty was the largest product category by item sales. Credit cards accounted for most recorded payments. Another interesting finding was that orders with lower customer ratings tended to take longer to arrive. This is worth investigating further, although the data does not prove that delivery delays alone caused the lower ratings.

## How the analysis works

The source data is spread across several tables. Payments and item prices are first summed separately for each order, so joining them does not accidentally multiply sales figures. Where an order has multiple reviews, the latest one is used.

Delivery time is measured from purchase to customer delivery for orders marked delivered, excluding missing or negative durations. An order is late when the actual delivery date falls after the estimated date. Missing values are excluded from the relevant averages.

Item sales exclude freight. Recorded payments include all order statuses and should not be treated as net revenue. Weekday and weekend totals are not adjusted for the number of days in each group. Five-star order counts by payment method may overlap. The first and last years are incomplete.

## Run the dashboard locally

Clone the repository and open its folder in a terminal:

```bash
git clone https://github.com/Deepakmurugesh25/ecommerce-analytics-project.git
cd ecommerce-analytics-project
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The dashboard reads the included aggregate JSON file, so the raw dataset is not needed to explore it.

To recalculate the metrics, download the original [Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), extract the CSV files and run:

```bash
python build_data.py /path/to/csv-folder
```

## Repository guide

- `app.py` — interactive Python dashboard
- `build_data.py` — data preparation and KPI calculations
- `data/summary.json` — aggregated results
- `requirements.txt` — Python dependencies
- `data/README.md` — original CSV download instructions and dataset verification
- `sql/analysis.sql` — revised MySQL 8 queries for the five original business questions
- `dashboards/README.md` — Excel, Power BI and Tableau dashboard inventory and rebuild guide

## Original BI work and Python extension

The supplied original group project includes Excel, Power BI and Tableau dashboards, plus MySQL queries. Those native workbooks are not published here because individual redistribution rights and embedded data have not been verified. The dashboard guide documents their scope. Python is an additional portfolio enhancement, not a replacement for the original tools.

## Business recommendations

Investigate delivery delays by seller and carrier, review stock availability in popular categories, and test promotions using average daily spending rather than raw weekday and weekend totals.

## Source and credits

The original work was a group training project. This portfolio redevelopment uses AI-assisted Python code and documentation; it is not a claim of sole authorship or work commissioned by Olist. The recommendations are analytical suggestions, not implemented commercial improvements.

Data: Olist Brazilian E-Commerce Public Dataset, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The aggregate data adaptation is shared under the same license. Raw customer records, original group submissions and proprietary BI files are not included.
