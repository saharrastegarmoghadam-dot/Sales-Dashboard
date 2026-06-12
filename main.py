import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("sales.csv")

# Display first rows
print(df.head())

# Total Sales
print("\nTotal Sales:")
print(df["Sales"].sum())

# Average Sales
print("\nAverage Sales:")
print(df["Sales"].mean())

# Top Products
print("\nTop Products:")
print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False))

# Sales by Product Chart
df.groupby("Product")["Sales"].sum().plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.show()

# Sales by Region Chart
df.groupby("Region")["Sales"].sum().plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()

# Monthly Sales Trend
df["Date"] = pd.to_datetime(df["Date"])

monthly_sales = df.groupby(df["Date"].dt.month)["Sales"].sum()

monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()