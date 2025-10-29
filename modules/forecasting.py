def forecast_demand(monthly_sales, product_id):
    product_sales = monthly_sales[monthly_sales['product_id'] == product_id].sort_values('sale_date')
    demand = product_sales['quantity'].rolling(window=2).mean().fillna(method='bfill')
    return demand.iloc[-1] if not demand.empty else 0