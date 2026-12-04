import pandas as pd

df = pd.read_csv('Resume.csv')

with open('dataset_analysis.txt', 'w') as f:
    f.write("=" * 50 + "\n")
    f.write("DATASET ANALYSIS\n")
    f.write("=" * 50 + "\n\n")
    
    f.write("Columns: " + str(df.columns.tolist()) + "\n\n")
    f.write("Shape: " + str(df.shape) + "\n\n")
    
    f.write("=" * 50 + "\n")
    f.write("CATEGORY DISTRIBUTION\n")
    f.write("=" * 50 + "\n")
    f.write(df['Category'].value_counts().to_string() + "\n\n")
    
    f.write("=" * 50 + "\n")
    f.write("MISSING VALUES\n")
    f.write("=" * 50 + "\n")
    f.write(df.isnull().sum().to_string() + "\n\n")
    
    f.write("=" * 50 + "\n")
    f.write("SAMPLE RESUME TEXT (first 500 chars)\n")
    f.write("=" * 50 + "\n")
    f.write(str(df['Resume_str'].iloc[0][:500]) + "\n\n")
    
    f.write("=" * 50 + "\n")
    f.write("SAMPLE CATEGORY\n")
    f.write("=" * 50 + "\n")
    f.write(str(df['Category'].iloc[0]) + "\n")

print("Analysis complete. Check dataset_analysis.txt")
