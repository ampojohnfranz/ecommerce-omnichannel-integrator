import psycopg2
import requests
import random

# 1. Connect to PostgreSQL Server
conn = psycopg2.connect(
    host="localhost",
    database="ecommerce_v3",
    user="postgres",
    password="admin",
    port="5432"
)
cursor = conn.cursor()

print("Connected to PostgreSQL database.")

# 2. Extract Data from System A (Supplier / China API)
print("Extracting supplier data from API...")
url = "https://dummyjson.com/products?limit=10"
response = requests.get(url)
products = response.json().get("products", [])

# Load System A Data into supplier_costs table
for prod in products:
    p_id = prod["id"]
    p_name = prod["title"]
    # We simulate a wholesale cost price (e.g., 40% of retail price)
    cost_price = round(prod["price"] * 0.40, 2)

    cursor.execute("""
        INSERT INTO supplier_costs (product_id, product_name, cost_price)
        VALUES (%s, %s, %s)
        ON CONFLICT (product_id) DO UPDATE 
        SET cost_price = EXCLUDED.cost_price;
    """, (p_id, p_name, cost_price))

conn.commit()
print("SUCCESS: Supplier costs loaded into PostgreSQL.")

# 3. Extract/Simulate Data from System B (Amazon / Storefront Sales)
print("Simulating live Amazon sales data...")
for prod in products:
    p_id = prod["id"]
    retail_price = prod["price"]

    # Simulate 1 to 5 random sales orders for each product
    num_sales = random.randint(1, 5)
    for _ in range(num_sales):
        quantity = random.randint(1, 3)
        # Give a slight variation to retail price due to coupons/discounts
        actual_sale_price = round(retail_price * random.uniform(0.9, 1.0), 2)

        cursor.execute("""
            INSERT INTO amazon_sales (product_id, sale_price, quantity)
            VALUES (%s, %s, %s);
        """, (p_id, actual_sale_price, quantity))

conn.commit()
print("SUCCESS: Amazon storefront sales loaded into PostgreSQL.")

# Clean up connections
cursor.close()
conn.close()
print("Data pipeline execution complete.")