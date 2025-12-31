import pandas as pd

df = pd.read_csv("clean_prices.csv")
df.to_excel("price_dashboard.xlsx", index=False)

print("Excel dashboard created")
