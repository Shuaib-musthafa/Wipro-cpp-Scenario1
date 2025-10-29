import pandas as pd
df = pd.read_csv('sample.csv', skiprows=1, names=['product', 'price', 'quantity', 'category'])
# Convert 'price' and 'quantity' columns to integers (if needed for analysis)
df['price'] = df['price'].astype(int)
df['quantity'] = df['quantity'].astype(int)

# Display the first few rows and column types to confirm cleaning
print("First 5 rows of the DataFrame:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

# Save the cleaned data to a new CSV file in your project folder
df.to_csv('cleaned_data.csv', index=False)

print("\nData successfully cleaned and saved to cleaned_data.csv")
