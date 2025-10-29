import pandas as pd
def engineer_features(products, sales, inventory, competitor):
    sales['sale_date'] = pd.to_datetime(sales['sale_date'])
    monthly_sales = sales.groupby(['product_id', pd.Grouper(key='sale_date', freq='M')])['quantity'].sum().reset_index()
    avg_monthly_sales = monthly_sales.groupby('product_id')['quantity'].mean().reset_index(name='avg_monthly_sales')

    df = products.merge(avg_monthly_sales, on='product_id')
    df = df.merge(inventory, on='product_id')
    df = df.merge(competitor, on='product_id')

    df['stock_ratio'] = df['current_stock'] / df['avg_monthly_sales']
    df['price_gap'] = df['base_price'] - df['avg_competitor_price']
    return df, monthly_sales