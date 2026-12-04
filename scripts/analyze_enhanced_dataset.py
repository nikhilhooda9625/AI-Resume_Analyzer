import pandas as pd
import sys

# Redirect output to file
sys.stdout = open('dataset_analysis_report.txt', 'w', encoding='utf-8')

print("=" * 70)
print("ENHANCED DATASET ANALYSIS REPORT")
print("=" * 70)

# Load dataset
df = pd.read_csv('AI_Resume_Analyzer_Enhanced_Dataset.csv')

print("\n1. DATASET SHAPE")
print("-" * 70)
print(f"Total Rows: {df.shape[0]}")
print(f"Total Columns: {df.shape[1]}")

print("\n2. COLUMN NAMES")
print("-" * 70)
for i, col in enumerate(df.columns, 1):
    print(f"{i}. {col}")

print("\n3. CATEGORY DISTRIBUTION")
print("-" * 70)
category_counts = df['Category'].value_counts()
print(f"Total Unique Categories: {len(category_counts)}")
print("\nCount per Category:")
print(category_counts)

print("\n4. MISSING VALUES ANALYSIS")
print("-" * 70)
missing = df.isnull().sum()
print(missing)
print(f"\nTotal Missing Values: {missing.sum()}")

print("\n5. DATA TYPES")
print("-" * 70)
print(df.dtypes)

print("\n6. SAMPLE DATA - FIRST ROW")
print("-" * 70)
print(f"ID: {df['ID'].iloc[0]}")
print(f"Category: {df['Category'].iloc[0]}")
print(f"Skills: {df['Skills'].iloc[0]}")
print(f"Experience Years: {df['Experience_Years'].iloc[0]}")
print(f"Education Level: {df['Education_Level'].iloc[0]}")
print(f"Salary Expectation: {df['Salary_Expectation'].iloc[0]}")
print(f"Email: {df['Email'].iloc[0]}")
print(f"Phone: {df['Phone'].iloc[0]}")
print(f"Location: {df['Location'].iloc[0]}")
print(f"Projects: {df['Projects'].iloc[0]}")
print(f"Certifications: {df['Certifications'].iloc[0]}")
print(f"Languages: {df['Languages'].iloc[0]}")
print(f"College Name: {df['College_Name'].iloc[0]}")
print(f"Graduation Year: {df['Graduation_Year'].iloc[0]}")
print(f"Current Company: {df['Current_Company'].iloc[0]}")
print(f"Previous Companies: {df['Previous_Companies'].iloc[0]}")
print(f"Notice Period: {df['Notice_Period'].iloc[0]}")

print("\n7. RESUME TEXT SAMPLE (first 300 chars)")
print("-" * 70)
print(df['Resume_str'].iloc[0][:300])

print("\n8. STATISTICAL SUMMARY")
print("-" * 70)
if df['Experience_Years'].dtype in ['float64', 'int64']:
    print(f"Experience Years - Min: {df['Experience_Years'].min()}, Max: {df['Experience_Years'].max()}, Mean: {df['Experience_Years'].mean():.2f}")

print("\n9. DUPLICATE RECORDS")
print("-" * 70)
duplicates = df.duplicated().sum()
print(f"Duplicate Rows: {duplicates}")

print("\n" + "=" * 70)
print("ANALYSIS COMPLETE")
print("=" * 70)

sys.stdout.close()
print("Analysis saved to dataset_analysis_report.txt")
