import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    base_price REAL
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    sale_date TEXT,
    quantity INTEGER
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory (
    product_id INTEGER,
    current_stock INTEGER
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS competitor_prices (
    product_id INTEGER,
    competitor_name TEXT,
    price REAL,
    date TEXT
);
""")

conn.commit()
conn.close()
print("✅ Database created.")