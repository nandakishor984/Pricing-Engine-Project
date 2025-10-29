import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

products = [
    (1, "Laptop", "Electronics", 50000),
    (2, "Shoes", "Fashion", 3000),
    (3, "Watch", "Accessories", 7000)
]
cursor.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", products)

sales = [
    (1, 1, "2025-07-01", 10),
    (2, 1, "2025-08-01", 12),
    (3, 2, "2025-07-01", 20),
    (4, 2, "2025-08-01", 18),
    (5, 3, "2025-07-01", 5),
    (6, 3, "2025-08-01", 6)
]
cursor.executemany("INSERT INTO sales VALUES (?, ?, ?, ?)", sales)

inventory = [(1, 50), (2, 100), (3, 30)]
cursor.executemany("INSERT INTO inventory VALUES (?, ?)", inventory)

competitor_prices = [
    (1, "BrandX", 52000, "2025-08-01"),
    (2, "BrandY", 2800, "2025-08-01"),
    (3, "BrandZ", 7500, "2025-08-01")
]
cursor.executemany("INSERT INTO competitor_prices VALUES (?, ?, ?, ?)", competitor_prices)

conn.commit()
conn.close()
print("✅ Sample data inserted.")