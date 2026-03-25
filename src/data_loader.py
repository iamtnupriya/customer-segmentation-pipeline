import pandas as pd
from src.db_connection import get_connection


def create_table():
    conn = get_connection()
    cur = conn.cursor()

    with open('sql/schema.sql', 'r') as file:
        cur.execute(file.read())

    conn.commit()
    cur.close()
    conn.close()


def load_csv_to_db():
    conn = get_connection()
    cur = conn.cursor()

    df = pd.read_csv('data/customers.csv')

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO transactions (customer_id, order_id, order_date, amount)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (order_id) DO NOTHING
        """, (
            int(row['customer_id']),
            int(row['order_id']),
            row['order_date'],
            float(row['amount'])
        ))

    conn.commit()
    cur.close()
    conn.close()


def create_customer_summary():
    conn = get_connection()
    cur = conn.cursor()

    # Drop table if exists (to avoid error on rerun)
    cur.execute("DROP TABLE IF EXISTS customer_summary;")

    with open('sql/aggregation.sql', 'r') as file:
        cur.execute(file.read())

    conn.commit()
    cur.close()
    conn.close()


if __name__ == "__main__":
    print("Step 1: Creating table...")
    create_table()

    print("Step 2: Loading CSV data...")
    load_csv_to_db()

    print("Step 3: Creating customer summary...")
    create_customer_summary()

    print("Data pipeline executed successfully!")