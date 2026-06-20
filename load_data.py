import pandas as pd
from sqlalchemy import create_engine

# sqlite database
engine = create_engine("sqlite:///db.sqlite")

# file paths
customers_path = "data/olist_customers_dataset.csv"
orders_path = "data/olist_orders_dataset.csv"
order_items_path = "data/olist_order_items_dataset.csv"
order_payments_path = "data/olist_order_payments_dataset.csv"

# load csvs
customers_df = pd.read_csv(customers_path)
orders_df = pd.read_csv(orders_path)
order_items_df = pd.read_csv(order_items_path)
order_payments_df = pd.read_csv(order_payments_path)

# write to sqlite
customers_df.to_sql("customers", engine, if_exists="replace", index=False)
orders_df.to_sql("orders", engine, if_exists="replace", index=False)
order_items_df.to_sql("order_items", engine, if_exists="replace", index=False)
order_payments_df.to_sql("order_payments", engine, if_exists="replace", index=False)

print("Data loaded successfully.")

# Sanity checks
for table in ["customers", "orders", "order_items", "order_payments"]:
    count = pd.read_sql(f"select count(*) as total_rows from {table}", engine)
    print(f"{table}: {count["total_rows"].iloc[0]} rows")