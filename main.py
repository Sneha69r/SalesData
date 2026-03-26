import pandas as pd

def load_data(file):
    try:
        df = pd.read_csv(file)
        print("Data loaded successfully")
        return df
    except Exception as e:
        print("Error loading file:", e)

def clean_data(df):
    df.dropna(inplace=True)
    df['date'] = pd.to_datetime(df['date'])
    return df

def analyze_data(df):
    total_sales = df['amount'].sum()

    sales_by_product = df.groupby('product')['amount'].sum()

    monthly_sales = df.groupby(df['date'].dt.month)['amount'].sum()

    return total_sales, sales_by_product, monthly_sales

def save_results(df):
    df.to_csv("cleaned_data.csv", index=False)
    print("Cleaned data saved")

def main():
    df = load_data("sales.csv")
    df = clean_data(df)

    total, product_sales, monthly = analyze_data(df)

    print("\nTotal Sales:", total)
    print("\nSales by Product:\n", product_sales)
    print("\nMonthly Sales:\n", monthly)

    save_results(df)

if __name__ == "__main__":
    main()