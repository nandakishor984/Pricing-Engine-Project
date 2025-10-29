import pandas as pd
import streamlit as st
from modules.data_loader import load_data
from modules.feature_engineering import engineer_features
from modules.forecasting import forecast_demand
from modules.pricing_logic import recommend_price
from modules.visualization import plot_price_comparison, plot_demand_vs_stock
from modules.reporting import save_report, log_action

st.set_page_config(page_title="Dynamic Pricing Engine", layout="wide")
st.title("🛍️ Smart Dynamic Pricing Engine")

products, sales, inventory, competitor = load_data("ecommerce.db")
df, monthly_sales = engineer_features(products, sales, inventory, competitor)

df['forecasted_demand'] = df['product_id'].apply(lambda pid: forecast_demand(monthly_sales, pid))
df['recommended_price'] = df.apply(recommend_price, axis=1)

st.subheader("📊 Pricing Recommendations")
st.dataframe(df[['name', 'category', 'base_price', 'avg_competitor_price', 'forecasted_demand', 'stock_ratio', 'recommended_price']])

plot_price_comparison(df)
st.image("charts/price_comparison.png")

plot_demand_vs_stock(df)
st.image("charts/demand_vs_stock.png")

if st.button("📁 Export Report"):
    save_report(df)
    log_action("Pricing report generated via Streamlit.")
    st.success("Report exported to /reports/pricing_recommendations.csv")