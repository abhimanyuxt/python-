import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Order_ID": range(1001, 1021),

    "Date": [
        "2026-01-05", "2026-01-08", "2026-01-12",
        "2026-01-18", "2026-01-22", "2026-02-03",
        "2026-02-07", "2026-02-10", "2026-02-15",
        "2026-02-20", "2026-03-02", "2026-03-05",
        "2026-03-11", "2026-03-15", "2026-03-19",
        "2026-03-22", "2026-04-04", "2026-04-08",
        "2026-04-12", "2026-04-18"
    ],

    "Product": [
        "Laptop", "Phone", "Tablet", "Laptop", "Monitor",
        "Phone", "Laptop", "Tablet", "Phone", "Monitor",
        "Laptop", "Phone", "Tablet", "Laptop", "Monitor",
        "Phone", "Tablet", "Laptop", "Phone", "Monitor"
    ],

    "Category": [
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Accessories", "Electronics",
        "Electronics", "Electronics", "Electronics",
        "Accessories", "Electronics", "Electronics",
        "Electronics", "Electronics", "Accessories",
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Accessories"
    ],

    "Region": [
        "North", "South", "East", "North", "West",
        "South", "East", "North", "West", "South",
        "North", "East", "South", "West", "North",
        "East", "South", "North", "West", "East"
    ],

    "Sales": [
        75000, 30000, 25000, 82000, 12000,
        35000, 90000, 28000, 42000, 15000,
        95000, 45000, 32000, 88000, 14000,
        48000, 31000, np.nan, 50000, 16000
    ],

    "Profit": [
        12000, 6000, 4500, 14000, 2000,
        7000, 16000, 5000, 8500, 2500,
        18000, 9000, 5500, 15500, 2200,
        9500, 5200, 13000, np.nan, 2800
    ],

    "Units": [
        5, 10, 8, 6, 4, 12, 7, 9, 14, 5,
        8, 15, 10, 6, 4, 16, 11, 7, 18, 5
    ]
})
#inspection of the data
print(df.head(5))
print(df.info())
print(df.shape)
print(df.describe())
print(df.isnull().sum())
print(df.tail(5))

#cleaning the data
print(df.duplicated().sum())
df["Sales"] = df["Sales"].fillna(df["Sales"].median())
df["Profit"] = df["Profit"].fillna(df["Profit"].median())
df["Date"] = pd.to_datetime(df["Date"])
print(df)
print(df.isnull().sum())

#analysis of the data
print(df.groupby("Product")["Sales"].sum())
print(df.groupby("Product")["Profit"].sum())
regional_sales = df.groupby("Region").agg(
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
)
print(regional_sales)
print(df[(df["Sales"] > 50000) & (df["Region"] == "North")])
print(
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)
print(df["Sales"].max())
print(df["Sales"].mean())
profit_by_product = df.groupby("Product")["Profit"].sum()
print(profit_by_product.idxmax())
print(profit_by_product.max())

#stats and outliers
print(df["Sales"].mean())
print(df["Sales"].median())
print(df["Profit"].mean())
print(df["Profit"].median())
print(df[["Sales", "Profit", "Units"]].corr())

print("Outliers in Sales: ")
q1=df["Sales"].quantile(.25)
q3=df["Sales"].quantile(.75)
IQR=q3-q1
lower = q1 - 1.5*IQR
upper = q3 + 1.5*IQR
print(q1)
print(q3)
print(IQR)
print(lower)
print(upper)
outliers = df[
    (df["Sales"] < lower) |
    (df["Sales"] > upper)
]
print(outliers)

#pandas revision
targets = pd.DataFrame({
    "Region": ["North", "South", "East", "West"],
    "Target": [200000, 150000, 180000, 100000]
})

managers = pd.DataFrame({
    "Region": ["North", "South", "East"],
    "Manager": ["Aman", "Rahul", "Priya"]
})

print(pd.merge(df, targets, on="Region", how="left"))
print(pd.merge(df, managers, on="Region", how="inner"))
print(pd.merge(df, targets, on="Region", how="outer"))

jan = df[df["Date"].dt.month == 1]
feb = df[df["Date"].dt.month == 2]
print(pd.concat([jan, feb], axis=0) )

pivot = pd.pivot_table(
    df,
    values="Sales",
    index="Region",
    columns="Product",
    aggfunc="sum"
)
print(pivot)

#mom growth

df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Month_Name"] = df["Date"].dt.strftime("%B")

monthly = df.groupby(["Year", "Month"]).agg(
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum"),
    total_units=("Units", "sum")
)
monthly["Previous_Sales"] = monthly["total_sales"].shift(1)

monthly["Sales_Change"] = (
    monthly["total_sales"] - monthly["Previous_Sales"]
)
monthly["MoM_Growth"] = (
    monthly["Sales_Change"] / monthly["Previous_Sales"]
) * 100
print(monthly)

#visaulization
plt.figure(figsize=(10, 5))
plt.plot(
    monthly.index.get_level_values("Month"),
    monthly["total_sales"],
    marker="o"
)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()

#business insights
print("Highest sales month:", monthly["total_sales"].idxmax())
print("Highest MoM growth month:", monthly["MoM_Growth"].idxmax())
print("January to April change:",
      monthly["total_sales"].iloc[-1] - monthly["total_sales"].iloc[0])













