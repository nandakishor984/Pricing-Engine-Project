import seaborn as sns
import matplotlib.pyplot as plt

def plot_price_comparison(df):
    sns.barplot(data=df, x='name', y='recommended_price', color='skyblue')
    sns.barplot(data=df, x='name', y='base_price', color='gray')
    plt.xticks(rotation=45)
    plt.title("Base vs Recommended Prices")
    plt.tight_layout()
    plt.savefig("charts/price_comparison.png")

def plot_demand_vs_stock(df):
    sns.scatterplot(data=df, x='stock_ratio', y='forecasted_demand', hue='category')
    plt.title("Forecasted Demand vs Stock Ratio")
    plt.tight_layout()
    plt.savefig("charts/demand_vs_stock.png")