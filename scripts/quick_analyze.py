import pandas as pd

# Read only first 100 rows to analyze structure
df = pd.read_csv('Resume.csv', nrows=100)

print("Columns:", df.columns.tolist())
print("Shape (sample):", df.shape)
print("\nCategory distribution (sample):")
print(df['Category'].value_counts())
print("\nMissing values (sample):")
print(df.isnull().sum())
