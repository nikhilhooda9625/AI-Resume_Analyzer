import pandas as pd

with open('columns_info.txt', 'w') as f:
    df = pd.read_csv('AI_Resume_Analyzer_Enhanced_Dataset.csv', nrows=10)
    f.write("Columns: " + str(df.columns.tolist()) + "\n")
    f.write("Shape: " + str(df.shape) + "\n")
    f.write("\nFirst row data:\n")
    f.write("Category: " + str(df['Category'].iloc[0]) + "\n")
    f.write("Skills: " + str(df['Skills'].iloc[0]) + "\n")
    f.write("Experience: " + str(df['Experience_Years'].iloc[0]) + "\n")
    f.write("Education: " + str(df['Education_Level'].iloc[0]) + "\n")
    f.write("Salary: " + str(df['Salary_Expectation'].iloc[0]) + "\n")
