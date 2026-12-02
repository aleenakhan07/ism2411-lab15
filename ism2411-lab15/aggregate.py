import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1: 
print(df.groupby("region")["revenue"].sum().reset_index())

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Exercise 2: 

df["month"] = df["order_date"].dt.month
print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]
print(by_region.sort_values("aov", ascending=False))

by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

print(by_region)


# Exercise 3: 

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())

plt.hist(df["revenue"], bins=20, color="steelblue")
plt.title("Distribution of Order Size")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png")
plt.show()


