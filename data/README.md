# Original data

The project uses the nine CSV tables in the [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), licensed CC BY-NC-SA 4.0.

All nine separately supplied CSV files match the original training archive byte-for-byte (SHA-256). Their table names and record counts match published descriptions of the Kaggle dataset; exact comparison against a freshly downloaded Kaggle archive remains unverified.

Download the original CSVs from Kaggle and place them in data/raw/ locally. Run python build_data.py data/raw to regenerate the committed aggregate summary. Raw CSVs are not committed here.

| Table | Rows |
|---|---:|
| Customers | 99441 |
| Geolocation | 1000163 |
| Items | 112650 |
| Payments | 103886 |
| Reviews | 99224 |
| Orders | 99441 |
| Products | 32951 |
| Sellers | 3095 |
| Category translations | 71 |
