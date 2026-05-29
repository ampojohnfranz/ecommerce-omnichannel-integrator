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

# 2. SQL Query to join tables and aggregate profit metrics
profit_query = """
    SELECT 
        sc.product_name,
        SUM(asales.quantity) as total_units_sold,
        SUM(asales.quantity * asales.sale_price) as total_revenue,
        SUM(asales.quantity * sc.cost_price) as total_cost,
        SUM(asales.quantity * asales.sale_price) - SUM(asales.quantity * sc.cost_price) as net_profit
    FROM amazon_sales asales
    JOIN supplier_costs sc ON asales.product_id = sc.product_id
    GROUP BY sc.product_name
    ORDER BY net_profit DESC;
"""

print("Executing profit transformation query...\n")
cursor.execute(profit_query)
report = cursor.fetchall()

# 3. Print the formatted report
print(f"{'Product Name':<30} | {'Units':<6} | {'Revenue':<10} | {'Cost':<10} | {'Net Profit':<10}")
print("-" * 75)
for row in report:
    name, units, revenue, cost, profit = row
    print(f"{name:<30} | {units:<6} | ${revenue:<9.2f} | ${cost:<9.2f} | ${profit:<9.2f}")

cursor.close()
conn.close()