import pandas as pd

# Load dataset
df = pd.read_csv('Resume.csv')

print("=" * 50)
print("DATASET ANALYSIS")
print("=" * 50)

print("\nColumns:", df.columns.tolist())
print("\nShape:", df.shape)

print("\n" + "=" * 50)
print("CATEGORY DISTRIBUTION")
print("=" * 50)
print(df['Category'].value_counts())

print("\n" + "=" * 50)
print("MISSING VALUES")
print("=" * 50)
print(df.isnull().sum())

print("\n" + "=" * 50)
print("SAMPLE RESUME TEXT (first 500 chars)")
print("=" * 50)
print(df['Resume_str'].iloc[0][:500])

print("\n" + "=" * 50)
print("SAMPLE CATEGORY")
print("=" * 50)
print(df['Category'].iloc[0])
