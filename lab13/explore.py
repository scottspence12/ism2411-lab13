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