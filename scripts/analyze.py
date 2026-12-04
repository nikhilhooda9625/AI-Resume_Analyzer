import pandas as pd

df = pd.read_csv('Resume.csv')

with open('analysis_result.txt', 'w', encoding='utf-8') as f:
    f.write("DATASET ANALYSIS\n")
    f.write("=" * 50 + "\n\n")
    f.write("Columns: " + str(df.columns.tolist()) + "\n")
    f.write("Shape: " + str(df.shape) + "\n\n")
    f.write("Categories:\n" + df['Category'].value_counts().to_string() + "\n\n")
    f.write("Missing values:\n" + df.isnull().sum().to_string() + "\n")
