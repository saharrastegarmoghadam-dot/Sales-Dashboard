import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")

print(df.head())
df = df.dropna()
print("Total Sales:", df["Sales"].sum())
top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

print("\nTop Products:")
print(top_products.head(5))
df["Date"] = pd.to_datetime(df["Date"])
monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["Sales"].sum()

monthly_sales.plot(kind="line", figsize=(10,5))
plt.title("Monthly Sales Trend")
plt.show()
region_sales = df.groupby("Region")["Sales"].sum()

region_sales.plot(kind="bar", figsize=(8,5))
plt.title("Sales by Region")
plt.show()