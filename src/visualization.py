import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


def load_data():
    file_path = 'data/customer_segments.csv'

    if not os.path.exists(file_path):
        raise FileNotFoundError("customer_segments.csv not found. Run segmentation step first.")

    df = pd.read_csv(file_path)
    return df


def plot_segment_distribution(df):
    plt.figure()
    df['segment'].value_counts().plot(kind='bar')
    plt.title("Customer Segment Distribution")
    plt.xlabel("Segment")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()


def plot_monetary_distribution(df):
    plt.figure()
    sns.boxplot(x='segment', y='monetary', data=df)
    plt.title("Monetary Value by Segment")
    plt.xlabel("Segment")
    plt.ylabel("Monetary")
    plt.tight_layout()
    plt.show()


def plot_frequency_vs_monetary(df):
    plt.figure()
    sns.scatterplot(x='frequency', y='monetary', hue='segment', data=df)
    plt.title("Frequency vs Monetary")
    plt.xlabel("Frequency")
    plt.ylabel("Monetary")
    plt.legend(title='Segment')
    plt.tight_layout()
    plt.show()


def plot_recency_distribution(df):
    plt.figure()
    sns.histplot(df['recency'], bins=10)
    plt.title("Recency Distribution")
    plt.xlabel("Recency (days)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()


def main():
    print("Loading data...")
    df = load_data()

    print("Generating visualizations...")

    plot_segment_distribution(df)
    plot_monetary_distribution(df)
    plot_frequency_vs_monetary(df)
    plot_recency_distribution(df)

    print("Visualization completed!")


if __name__ == "__main__":
    main()