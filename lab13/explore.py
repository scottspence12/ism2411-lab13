import pandas as pd

# Ex 1
print("--- EXERCISE 1 ---")
df = pd.read_csv('data/retail_sales.csv')
print("Head:")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data Types:\n", df.dtypes)

# Ex 2
print("\n--- EXERCISE 2 ---")
south = df[df['region'] == 'South']
print("South Row Count:", len(south))
print("South head")
print(south.head())

# Ex 3
print("\n--- EXERCISE 3 ---")
top_5 = df.sort_values('revenue', ascending=False).head(5)
print("Top 5 Revenue Rows:")
print(top_5)

# Ex4
print("\n--- EXERCISE 4 ---")
big_south = df[(df['region']=='South') & (df['revenue']>1000)]
print("Length of Big South Rows:", len(big_south))
print("Big South First 5 Rows:")
print(big_south.head())

# Ex5
print("\n--- EXERCISE 5 ---")
df['per_unit'] = df['revenue'] / df['quantity']
print("Head with per_unit column:")
print(df.head())
mean_per_unit = df['per_unit'].mean()
print("Mean per_unit:", mean_per_unit)

# Ex6
print("\n--- EXERCISE 6 ---")
print("Unique regions:", df['region'].unique())
print("Region value counts:\n", df['region'].value_counts())

# Ex7
print("\n--- EXERCISE 7 ---")
subset_df = df[['region', 'product', 'revenue']]
print("Subset DataFrame Shape:", subset_df.shape)

#Ex8
print("\n--- EXERCISE 8 ---")
df.to_csv('data/explored.csv', index=False)
print("Explored data saved to 'data/explored.csv'")