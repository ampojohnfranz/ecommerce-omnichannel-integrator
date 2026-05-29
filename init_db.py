import psycopg2

# 1. Connect to the ledger
conn = psycopg2.connect(
    host="localhost",
    database="ecommerce_v3",
    user="postgres",
    password="admin",
    port="5432"
)
cursor = conn.cursor()

# 2. Build the China Cabinet (Costs)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS supplier_costs (
        product_id INT PRIMARY KEY,
        product_name VARCHAR(255),
        cost_price DECIMAL(10, 2)
    )
""")

# 3. Build the Amazon Cabinet (Revenue)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS amazon_sales (
        sale_id SERIAL PRIMARY KEY,
        product_id INT,
        sale_price DECIMAL(10, 2),
        quantity INT,
        sale_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (product_id) REFERENCES supplier_costs(product_id)
    )
""")

conn.commit()
print("SUCCESS: Ledger tables 'supplier_costs' and 'amazon_sales' have been created.")

cursor.close()
conn.close()