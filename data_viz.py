import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned CSV file created in the previous step
df = pd.read_csv('cleaned_data.csv') 

# Set figure size for both plots
plt.figure(figsize=(6,6))

# --- Plot 1: Price Distribution Histogram ---
sns.histplot(df['price'], bins=10, kde=True)
plt.title('Price Distribution of Products')
plt.xlabel('Price')
plt.ylabel('Count')
plt.savefig('price_distribution.png')
plt.show() # This command shows the plot in an interactive session, but saves the file on the server

# Reset figure size for the next plot
plt.figure(figsize=(6,6))

# --- Plot 2: Quantity by Category Bar Plot ---
# Note: You may need to replace df with your actual DataFrame name if different
sns.barplot(x='category', y='quantity', data=df, errorbar='sd', estimator='sum')
plt.title('Quantity By Category')
plt.ylabel('Quantity (by category)')
plt.savefig('quantity_by_category.png')
plt.show() # Saves the file on the server
