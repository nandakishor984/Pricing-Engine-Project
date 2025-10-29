import math

def recommend_price(row):
    base = row['base_price']
    competitor = row['avg_competitor_price']
    demand = row['forecasted_demand']
    stock_ratio = row['stock_ratio']

    if demand > 10 and base < competitor:
        return math.ceil(base * 1.10)
    elif demand < 5 and stock_ratio > 2:
        return math.ceil(base * 0.85)
    else:
        return base