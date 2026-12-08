import pandas as pd

df = pd.read_csv("train.csv")
print("Original shape:", df.shape)

# 1. Dates: file uses dd/mm/yyyy
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%d/%m/%Y")

# 2. Duplicates: same order + product + sales (ignoring Row ID)
cols = [c for c in df.columns if c != "Row ID"]
print("Duplicate rows removed:", df.duplicated(subset=cols).sum())
df = df.drop_duplicates(subset=cols)

# 3. Missing Postal Code (all 11 rows are Burlington, Vermont -> 05408)
df["Postal Code"] = df["Postal Code"].fillna(5408)
df["Postal Code"] = df["Postal Code"].astype(int).astype(str).str.zfill(5)

# 4. Text trimming
for c in ["Segment", "Region", "Category", "Sub-Category", "State", "City", "Product Name"]:
    df[c] = df[c].str.strip()

# 5. New columns
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Month Name"] = df["Order Date"].dt.strftime("%b")
df["Quarter"] = "Q" + df["Order Date"].dt.quarter.astype(str)
df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)
df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days

df = df.sort_values("Order Date").reset_index(drop=True)
df.to_csv("cleaned_data.csv", index=False)
print("Cleaned shape:", df.shape)
print(df[["Order Date", "Year", "Quarter", "Shipping Days", "Sales"]].head())
