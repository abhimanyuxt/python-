import pandas as pd

df = pd.DataFrame({
    "Region": ["North", "South", "North", "South", "East", "East"],
    "Product": ["Laptop", "Laptop", "Phone", "Phone", "Laptop", "Phone"],
    "Sales": [50000, 40000, 30000, 25000, 45000, 20000],
    "Profit": [10000, 8000, 6000, 5000, 9000, 4000]
})

pivot = pd.pivot_table(
    df,
    values=["Sales", "Profit"],
    index=["Region"],
    columns=["Product"],
    aggfunc={"Sales": "sum", "Profit": "sum"},
)

def sales_category(sales):
    if sales <30000:
        return "Low"
    elif sales < 40000:
        return "Medium"
    else:
        return "High"

df["Sales_Category"] = df["Sales"].apply(sales_category)  

df["Region_Average"] = df.groupby("Region")["Sales"].transform("mean")
