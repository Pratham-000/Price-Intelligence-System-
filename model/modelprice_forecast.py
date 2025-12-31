import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("clean_prices.csv")

X = [[i] for i in range(len(df))]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

future_price = model.predict([[len(df) + 5]])
print("Predicted future price:", round(future_price[0], 2))
