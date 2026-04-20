import pandas as pd
from datetime import datetime


def load_data(file_path):
    """
    Load CSV data into pandas dataframe
    """
    print(f"📁 Loading data from {file_path}")
    df = pd.read_csv(file_path)
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns\n")
    return df


def explore_data(df):
    print("=" * 60)
    print("DATA EXPLORATION")
    print("=" * 60)

    print("\nFirst few rows")
    print(df.head())

    print("\nColumn data types")
    print(df.dtypes)

    print("\nNumerical statistics")
    print(df.describe())

    print("\nMissing values")
    print(df.isnull().sum())


def analyze_sales(df):
    print("=" * 60)
    print("SALES ANALYTICS")
    print("=" * 60)

    df['revenue'] = df['quantity'] * df['price']

    total_revenue = df['revenue'].sum()
    total_quantity = df['quantity'].sum()
    total_orders = len(df)

    print(f"Total Revenue: {total_revenue:,}")
    print(f"Total Quantity: {total_quantity:,}")
    print(f"Total Orders: {total_orders}")

    print("\nTop products by revenue")
    product_revenue = df.groupby('product')['revenue'].sum().sort_values(ascending=False)

    for product, revenue in product_revenue.items():
        print(f"{product}: {revenue}")


def save_summary(df, output_file):
    print(f"Saving summary to {output_file}")

    summary = df.groupby('product').agg({
        'quantity': 'sum',
        'revenue': 'sum',
        'customer_id': 'count'
    }).rename(columns={'customer_id': 'order_count'})

    summary['average_order_value'] = summary['revenue'] / summary['order_count']

    summary.to_csv(output_file)
    print("Summary saved successfully")

    return summary


def main():
    df = load_data("sample_sales.csv")

    explore_data(df)

    analyze_sales(df)

    summary = save_summary(df, "sales_summary.csv")

    print("=" * 60)
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    main()