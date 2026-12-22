import os
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# CSVs are expected in the project's data/ folder
DATA_DIR = Path(__file__).resolve().parent.parent / 'data'

url = URL.create(
    'postgresql+psycopg2',
    username=os.environ.get('PGUSER', 'postgres'),
    password=os.environ['PGPASSWORD'],    
    host=os.environ.get('PGHOST', 'localhost'),
    port=int(os.environ.get('PGPORT', 5432)),
    database=os.environ.get('PGDATABASE', 'nykaa'),
)
engine = create_engine(url)

# read the CSVs and give columns database-friendly names
def load(name):
    df = pd.read_csv(DATA_DIR / f'{name}.csv')
    df.columns = (df.columns.str.replace(r'\(.*?\)', '', regex=True).str.replace('%', 'pct')
                  .str.strip().str.lower().str.replace(r'[^a-z0-9]+', '_', regex=True))
    return df

customers, orders, products, channels = (load(n) for n in ['Customers', 'Orders', 'Products', 'Channels'])

# cleaning
customers['city'] = customers['city'].str.strip().replace({'Bombay': 'Mumbai'})
customers['first_order_date'] = pd.to_datetime(customers['first_order_date'], format='%d-%m-%Y').dt.date
orders['order_date'] = pd.to_datetime(orders['order_date'], format='%d-%m-%Y').dt.date

schema = """
DROP VIEW IF EXISTS sales;
DROP TABLE IF EXISTS orders, customers, products, channels;

CREATE TABLE channels (
    acquisition_channel text PRIMARY KEY,
    channel_type text,
    spend_jun_aug numeric,
    what_the_money_paid_for text);

CREATE TABLE products (
    product_id text PRIMARY KEY,
    product_name text, brand text, category text,
    mrp numeric);

CREATE TABLE customers (
    customer_id text PRIMARY KEY,
    first_order_date date,
    city text, city_tier text, age_group text,
    acquisition_channel text REFERENCES channels,
    welcome_offer text);

CREATE TABLE orders (
    order_id text PRIMARY KEY,
    order_date date,
    customer_id text REFERENCES customers,
    product_id text REFERENCES products,
    quantity int,
    discount_pct numeric,
    order_type text);
"""

view = """
CREATE VIEW sales AS
SELECT o.*, p.product_name, p.brand, p.category, p.mrp,
       c.city, c.city_tier, c.age_group, c.acquisition_channel, c.welcome_offer,
       p.mrp * o.quantity AS gross_sales,
       p.mrp * o.quantity * (1 - o.discount_pct / 100) AS net_revenue
FROM orders o
JOIN products p USING (product_id)
JOIN customers c USING (customer_id);
"""

with engine.begin() as con:   # all or nothing
    con.execute(text(schema))
    for name, df in [('channels', channels), ('products', products),
                     ('customers', customers), ('orders', orders)]:
        df.to_sql(name, con, if_exists='append', index=False)
    con.execute(text(view))

print(pd.read_sql('SELECT COUNT(*) AS orders, ROUND(SUM(net_revenue),2) AS net_revenue FROM sales', engine))