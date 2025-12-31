import pandas as pd

df = pd.read_csv("raw_prices.csv")
df["price"] = df["price"].str.replace("£", "").astype(float)
df.to_csv("clean_prices.csv", index=False)

print("Data cleaned → clean_prices.csv created")
