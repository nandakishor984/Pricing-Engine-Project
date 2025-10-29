import os
from datetime import datetime

def save_report(df):
    os.makedirs("reports", exist_ok=True)
    df.to_csv("reports/pricing_recommendations.csv", index=False)

def log_action(message):
    with open("reports/log.txt", 'a') as log:
        log.write(f"{datetime.now()} - {message}\n")