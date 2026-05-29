import psycopg2

try:
    # Attempting to connect to the central ledger
    conn = psycopg2.connect(
        host="localhost",
        database="ecommerce_v3",
        user="postgres",
        password="admin",
        port="5432"
    )
    print("SUCCESS: Headquarters (Python) is connected to the Central Ledger (PostgreSQL).")
    conn.close()

except Exception as e:
    print(f"FAILED: {e}")