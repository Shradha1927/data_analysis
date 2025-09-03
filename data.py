import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns  # For heatmap

# 1. Load CSV
df = pd.read_csv("sales_data.csv")

# Preview the data
print("First 5 rows:")
print(df.head())

print("\nData Summary:")
print(df.info())

print("\nStatistical Description:")
print(df.describe())

# 2. Basic Analysis (example: average of a selected column, say 'Sales')
if 'Sales' in df.columns:
    avg_sales = df['Sales'].mean()
    print(f"\nAverage Sales: {avg_sales:.2f}")

# 3. Visualizations

# Bar chart (e.g., average sales by category)
if 'Category' in df.columns and 'Sales' in df.columns:
    df.groupby('Category')['Sales'].mean().plot(kind='bar', figsize=(8, 5))
    plt.title("Average Sales by Category")
    plt.ylabel("Average Sales")
    plt.xlabel("Category")
    plt.show()

# Scatter plot (e.g., Sales vs Profit)
if 'Sales' in df.columns and 'Profit' in df.columns:
    plt.figure(figsize=(7, 5))
    plt.scatter(df['Sales'], df['Profit'], alpha=0.5)
    plt.title("Sales vs Profit")
    plt.xlabel("Sales")
    plt.ylabel("Profit")
    plt.show()

# Heatmap of correlations
plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", linewidths=0.5)
plt.title("Correlation Heatmap")
plt.show()
