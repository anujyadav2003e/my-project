import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Create dataset
data = {
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West"],
    "Sales": [200, 150, 300, 250, 180, 220, 280, 260],
    "Profit": [50, 30, 80, 60, 40, 55, 70, 65]
}

df = pd.DataFrame(data)

# Step 2: Basic Analysis
average_sales = df["Sales"].mean()
print("Average Sales:", average_sales)

print("\nSummary statistics:")
print(df.describe())

# Step 3: Visualizations

## (a) Bar Chart - Average Sales by Region
plt.figure(figsize=(6,4))
region_sales = df.groupby("Region")["Sales"].mean()
region_sales.plot(kind="bar", color="skyblue")
plt.title("Average Sales by Region")
plt.xlabel("Region")
plt.ylabel("Average Sales")
plt.show()

## (b) Scatter Plot - Sales vs Profit
plt.figure(figsize=(6,4))
plt.scatter(df["Sales"], df["Profit"], c="blue", alpha=0.6, s=80, edgecolors="black")
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

## (c) Heatmap - Correlation
plt.figure(figsize=(6,4))
sns.heatmap(df[["Sales", "Profit"]].corr(), annot=True, cmap="coolwarm", linewidths=0.5)
lt.title("Correlation Heatmap")
plt.show()
