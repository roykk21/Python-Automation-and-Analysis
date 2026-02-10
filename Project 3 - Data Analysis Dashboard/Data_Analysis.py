import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD THE DATA
def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
        print("✅ Data loaded successfully!")
        return df
    except FileNotFoundError:
        print("❌ Error: The file was not found.")
        return None

# 2. PERFORM ANALYSIS
def analyze_data(df):
    print("\n--- Basic Analysis ---")
    total_sales = df['Sales'].sum()
    avg_sales = df['Sales'].mean()
    max_sale = df['Sales'].max()
    
    print(f"Total Revenue: ${total_sales}")
    print(f"Average Sale Value: ${avg_sales:.2f}")
    print(f"Highest Single Sale: ${max_sale}")
    
    # Grouping data: Which product sold the most?
    product_totals = df.groupby('Product')['Sales'].sum()
    print("\nSales by Product:")
    print(product_totals)
    return product_totals

# 3. CREATE VISUALIZATION
def create_chart(product_totals):
    product_totals.plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title('Total Sales by Product')
    plt.xlabel('Product Name')
    plt.ylabel('Revenue ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save the chart as an image
    plt.savefig('sales_chart.png')
    print("\n📊 Chart generated and saved as 'sales_chart.png'")
    plt.show()

# 4. MAIN EXECUTION
if __name__ == "__main__":
    path = "sales_data.csv"
    data = load_data(path)
    
    if data is not None:
        stats = analyze_data(data)
        create_chart(stats)