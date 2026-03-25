import pandas as pd
from src.db_connection import get_connection


def load_data():
    conn = get_connection()
    query = "SELECT * FROM customer_summary"
    df = pd.read_sql(query, conn)
    conn.close()
    return df


def calculate_recency(df):
    df['last_purchase'] = pd.to_datetime(df['last_purchase'])

    today = pd.Timestamp("2024-04-01")
    df['recency'] = (today - df['last_purchase']).dt.days

    return df


def calculate_rfm_scores(df):

    # Recency
    df['R_score'] = pd.qcut(
        df['recency'],
        q=min(3, df['recency'].nunique()),
        labels=False,
        duplicates='drop'
    ) + 1

    # Frequency
    df['F_score'] = pd.qcut(
        df['frequency'],
        q=min(3, df['frequency'].nunique()),
        labels=False,
        duplicates='drop'
    ) + 1

    # Monetary
    df['M_score'] = pd.qcut(
        df['monetary'],
        q=min(3, df['monetary'].nunique()),
        labels=False,
        duplicates='drop'
    ) + 1

    return df


def create_rfm_segment(df):
    df['RFM_score'] = (
        df['R_score'].astype(str) +
        df['F_score'].astype(str) +
        df['M_score'].astype(str)
    )
    return df


def label_customers(df):
    def segment(row):
        score = int(row['R_score']) + int(row['F_score']) + int(row['M_score'])

        if score >= 7:
            return 'High Value'
        elif score >= 5:
            return 'Medium Value'
        else:
            return 'Low Value'

    df['segment'] = df.apply(segment, axis=1)
    return df

def save_data(df):
    df.to_csv('data/customer_segments.csv', index=False)


if __name__ == "__main__":
    df = load_data()
    df = calculate_recency(df)
    df = calculate_rfm_scores(df)
    df = create_rfm_segment(df)
    df = label_customers(df)
    save_data(df)

    print("Customer segmentation completed!")