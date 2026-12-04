import pandas as pd
df = pd.read_csv('AI_Resume_Analyzer_Enhanced_Dataset.csv', nrows=100)
print('COLUMNS:', df.columns.tolist())
print('SHAPE:', df.shape)
print('CATEGORIES:', df['Category'].unique()[:10])
print('MISSING:', df.isnull().sum().to_dict())
