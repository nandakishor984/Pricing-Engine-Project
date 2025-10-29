import sqlite3
import pandas as pd

def load_data(db_path):
    conn = sqlite3.connect(db_path)
    products = pd.read_sql("SELECT * FROM products", conn)
    sales = pd.read_sql("SELECT * FROM sales", conn)
    inventory = pd.read_sql("SELECT * FROM inventory", conn)
    competitor = pd.read_sql("""
        SELECT product_id, AVG(price) AS avg_competitor_price
        FROM competitor_prices
        GROUP BY product_id
    """, conn)
    conn.close()
    return products, sales, inventory, competitor