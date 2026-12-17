# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 5 | Question: 5.1
# Sales data cleaning with Pandas
import pandas as pd

# Data (kuch values jaanbujhkar None rakhi hain, aur 2 duplicate rows)
data = {
    "Order_ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 3, 8],
    "Date": ["2026-11-01"] * 17,
    "Region": ["North", "South", "East", "West", "North", None, "East", "West", "South",
               "North", "East", "South", "West", "North", "East", "East", "West"],
    "Category": ["Electronics", "Grocery", "Clothing", "Electronics", "Grocery", "Clothing",
                 "Electronics", None, "Grocery", "Clothing", "Electronics", "Grocery",
                 "Clothing", "Electronics", "Grocery", "Clothing", None],
    "Product": ["Phone", "Rice", "Shirt", "Laptop", "Oil", "Jeans", "Phone", "Laptop", "Rice",
                "Shirt", "Tablet", "Oil", "Jeans", "Phone", "Rice", "Shirt", "Laptop"],
    "Units_Sold": [5, 20, 10, 2, None, 8, 4, 3, 25, None, 6, 18, 7, 5, 22, 10, 3],
    "Unit_Price": [15000, 60, 800, 55000, 150, 1200, None, 52000, 60, 800, 20000, 150, 1200,
                   15000, None, 800, 52000],
}
df = pd.DataFrame(data)
print("Rows before cleaning:", len(df))
print("Missing values:\n", df.isnull().sum())

# 1. Duplicate hatao
df = df.drop_duplicates()
print("Rows after removing duplicates:", len(df))

# 2. Missing values bharo (number columns -> median, text columns -> mode)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# 3. Total_Sales column
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\nCleaned data:\n", df)

# 4. loc aur iloc
print("\nElectronics rows (loc):\n", df.loc[df["Category"] == "Electronics"])
print("\nFirst 3 rows (iloc):\n", df.iloc[0:3])

# 5. groupby summary
print("\nBy Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nBy Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe())

df.to_csv("cleaned_sales.csv", index=False)
