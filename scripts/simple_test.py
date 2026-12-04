import sys
sys.stdout = open('result.txt', 'w')

import pandas as pd
print("pandas imported successfully")
print("pandas version:", pd.__version__)

df = pd.read_csv('Resume.csv')
print("\nDataset loaded successfully")
print("Columns:", df.columns.tolist())
print("Shape:", df.shape)
print("\nFirst category:", df['Category'].iloc[0])

print("\nCategory distribution:")
print(df['Category'].value_counts())

print("\nMissing values:")
print(df.isnull().sum())

sys.stdout.close()
