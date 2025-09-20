import pandas as pd
import matplotlib.pyplot as plt
import os

# Create assets folder if it doesn't exist
os.makedirs("assets", exist_ok=True)

# Check current directory and files
print("Current directory:", os.getcwd())
print("Files in directory:", os.listdir())

# Load data from data folder
data = pd.read_csv("data/sales.csv")

# Show first rows
print("\nSample data:")
print(data.head())

# Basic statistics
print("\nSales statistics:")
print(data["Revenue"].describe())

# Top-5 products by revenue
top_products = (
    data.groupby("Product")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\nTop-5 products by revenue:")
print(top_products)

# Save report as CSV in assets folder
report = top_products.reset_index()
report.to_csv("assets/report.csv", index=False, encoding="utf-8-sig")
print("\nReport saved to assets/report.csv")

# Plot and save chart in assets folder
top_products.plot(kind="bar", figsize=(8, 5), title="Top-5 Products by Revenue")
plt.ylabel("Revenue")
plt.xlabel("Product")
plt.tight_layout()
plt.savefig("assets/top_products.png")  # save chart as PNG
print("Chart saved to assets/top_products.png")

# Show chart
plt.show()