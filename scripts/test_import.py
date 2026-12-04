try:
    import pandas as pd
    print("pandas imported successfully")
    print("pandas version:", pd.__version__)
    
    df = pd.read_csv('Resume.csv')
    print("\nDataset loaded successfully")
    print("Columns:", df.columns.tolist())
    print("Shape:", df.shape)
    print("\nFirst category:", df['Category'].iloc[0])
    
except ImportError as e:
    print("Import error:", e)
except Exception as e:
    print("Error:", e)
