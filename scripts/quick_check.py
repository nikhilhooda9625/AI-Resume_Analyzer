import pandas as pd

df = pd.read_csv('AI_Resume_Analyzer_Enhanced_Dataset.csv', nrows=5)

print("Columns:", df.columns.tolist())
print("\nShape:", df.shape)
print("\nFirst row categories:")
print("Category:", df['Category'].iloc[0])
print("Skills:", df['Skills'].iloc[0])
print("Experience:", df['Experience_Years'].iloc[0])
print("Education:", df['Education_Level'].iloc[0])
print("Salary:", df['Salary_Expectation'].iloc[0])
