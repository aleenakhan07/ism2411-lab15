import pandas as pd

import matplotlib.pyplot as plt

import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1: 
print(df.groupby("region")["revenue"].sum().reset_index())

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

# ## Q1: Revenue by Region
# Business question: Which region brings in the most revenue?

plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# The top region is South with $605,454.95 in total revenue.

# Exercise 2 & Exercise 6:

df["month"] = df["order_date"].dt.month
print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

print(by_region.sort_values("order_id", ascending=False))
# The region with the most orders is South with 1,465 orders.
# The region with the highest average order value is North at about $454.00.

by_region["aov"] = by_region["revenue"] / by_region["order_id"]
print(by_region.sort_values("aov", ascending=False))

# ## Q2: Monthly Revenue Trend
# Business question: Which month has the highest revenue, and how does revenue change over the year?

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()
print(monthly_revenue)

plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker="o", color="steelblue")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax(), "month"]
peak_revenue = monthly_revenue["revenue"].max()
average_revenue = monthly_revenue["revenue"].mean()
percent_above = (peak_revenue - average_revenue) / average_revenue * 100
print("Peak month:", peak_month)
print("Percent above average:", percent_above)

# The peak month is December (month 12) with $199,684.11 in revenue,
# which is about 26.5% above the monthly average.

by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

print(by_region)


# Exercise 3: 

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())

# ## Q3: Order Size Distribution
# Business question: What does a typical order look like, and are a few large orders pulling the average up?

plt.hist(df["revenue"], bins=20, color="steelblue")
plt.title("Distribution of Order Size")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png")
plt.show()

# The distribution is right-skewed because the mean ($409.32) is much higher than the median ($144.99). A business analyst should use the median to describe a typical order, because a few very large orders pull the mean up.

# Exercise 4: Which product category brings in the most revenue?
category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
category_revenue = category_revenue.sort_values("revenue", ascending=False)
print(category_revenue)

# I chose a bar chart because I am comparing totals across separate categories.
plt.bar(category_revenue["product_category"], category_revenue["revenue"], color="seagreen")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q4_custom.png")
plt.show()

# Electronics brings in the most revenue at $622,376.87, followed by Furniture.

# Exercise 5:

sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region_seaborn.png")
plt.show()

# Difference I observed: Seaborn's default look can be cleaner than matplotlib's. I also think the seaborn code is concise, cleaner, and less prone to mistakes.


# Reflection:

# 1. Yes. The bar charts for region and product category are easy to read, because the biggest bar is the answer. The monthly line chart is harder. The title only says "Monthly Revenue Trend", so someone has to look at the line to find the main point. I would change the title to something like "Revenue Peaks in December" and show the y-axis numbers with dollar signs. 

# 2. Findings as numbers with context:
# - Q1: The South region drove $605,454.95 in revenue, which is 28.6% above the average region ($470,758.98).
# - Q2: December drove $199,684.11 in revenue, which is 26.5% above the average month.
# - Q3: The median order is $144.99 but the mean is $409.32. The mean is about 2.8 times higher, so the data is right-skewed. The median is a better number for a typical order.

# 3. The hardest part was the peak month code, because it had many steps to find the biggest month and the percent above average. Using .agg() to get revenue and order count in one step was new for me too. For the capstone, I want to practice writing the findings sentences earlier, so I do not rush them at the end.