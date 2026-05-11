import pandas as pd
import matplotlib.pyplot as plt

# Read CSV
df = pd.read_csv(r"D:\DATA ANALYTICS\PYTHON CLASS\Retail_project\Sales_analysis.csv")

# Remove extra columns
df = df.drop(columns=["Unnamed: 24", "Unnamed: 25"])
 
# Clean Sales column
df["Sales"] = (
    df["Sales"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

# Convert to number
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

# Print total sales
print("Total Sales:", df["Sales"].sum())

# Chart
sales_by_category = df.groupby("Category")["Sales"].sum()

sales_by_category.plot(kind="bar")

plt.title("Sales by Category")

plt.show()

# Clean Profit column
df["Profit"] = (
    df["Profit"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

# Convert Profit to numeric
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")

# Total Profit
print("Total Profit:", df["Profit"].sum())

# Profit by Category
profit_by_category = df.groupby("Category")["Profit"].sum()

# Plot Profit Chart
plt.figure(figsize=(8,5))

profit_by_category.plot(kind="bar")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")

plt.show()
