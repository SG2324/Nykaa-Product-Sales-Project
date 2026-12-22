# Nykaa Sales and Customer Analysis

An end-to-end analysis of 2,000 Nykaa customers and 3,028 orders (June to October 2026): data cleaning, exploratory analysis, a PostgreSQL database, and a Power BI dashboard. It looks at what sells, where customers come from, and which of them come back.

!Nykaa [Dashboard](image.png)

## Business questions

1. How much are we selling, and what drives it?
2. Do customers come back after their first order?
3. Is marketing spend well used, and do welcome offers work?

## Tools

Python (pandas, matplotlib, seaborn, scikit-learn), PostgreSQL, SQLAlchemy, Power BI (DAX).

## Data

| File | Rows | Contents |
|---|---|---|
| `Customers.csv` | 2,000 | City, city tier, age group, acquisition channel, welcome offer |
| `Orders.csv` | 3,028 | Order date, customer, product, quantity, discount %, first or repeat order |
| `Products.csv` | 29 | Product name, brand, category, MRP |
| `Channels.csv` | 4 | Marketing spend (June to August) by channel |


## KPIs



## Key findings

**Sales and products**
- Skincare (34.5%) and Makeup (31.1%) bring about two thirds of net revenue.
- The top 5 products bring 31% of revenue. Gentle Skin Cleanser 250ml (Cetaphil) is the top seller at ₹1.70 lakh.

![alt text](image-5.png)

**Welcome offers and repeat buying**
- Customers given a 40% welcome offer reordered within 60 days at 11.8%, against 21.7% for 20% off and 30.3% for no offer.

![alt text](image-6.png)

**Channels**
- Organic (₹73) and Referral (₹150) are the cheapest ways to win a customer, against ₹383 for Google Ads and ₹424 for Instagram Influencer.
- Referral and Organic customers also spend more in their first 60 days.

<!-- SCREENSHOT 4: Channel page or chart showing CAC and repeat rate by channel.
     Save as powerbi/screenshots/channels.png -->
![Channels](powerbi/screenshots/channels.png)

**Customers**
- About 70% of customers have ordered only once, so the second order is the main growth opportunity.
- City tier and age group make little difference to repeat buying compared with the welcome offer.

![alt text](image-7.png)

## Notebook highlights

The notebook covers data quality checks, KPIs, exploratory charts, feature engineering (first-order features, price bands, RFM segments), cohort retention, significance tests, and a baseline model predicting 60-day repeat purchase.
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)
![alt text](image-1.png)


## How to run

1. Install the libraries: `pip install -r requirements.txt`
2. Open `notebooks/Nykaa_EDA_Feature_Engineering.ipynb` and run all cells.
3. To use PostgreSQL, create a database named `nykaa`, set your password in `sql/load_to_postgres.py`, and run it.
4. Open `powerbi/Nykaa_Dashboard.pbix` in Power BI Desktop. If the data source fails, go to **Transform data** → **Data source settings** and point it to your own database.

## Limitations

- The data has no product costs, returns or cancellations, so profit cannot be measured.
- No customers who first ordered after August are included, so the fall in new-customer revenue in September and October reflects the data, not falling demand.
- Marketing spend is a single June to August total per channel, so CAC cannot be split by month.

