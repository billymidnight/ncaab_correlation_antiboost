import pandas as pd
import openpyxl

# Load the Excel file
file_path = r"c:\Users\pritesh\Documents\Project Hub\ncaab\2024-2025_CBB_Box_Score_Team-Stats2 (1).xlsx"

# Get all sheet names
xl_file = pd.ExcelFile(file_path)
sheet_names = xl_file.sheet_names

print(f"=" * 80)
print(f"EXCEL FILE ANALYSIS: 2024-2025 NCAAB Box Score Team Stats")
print(f"=" * 80)
print(f"\nTotal Sheets Found: {len(sheet_names)}")
print(f"Sheet Names: {sheet_names}\n")

# Analyze each sheet
for i, sheet_name in enumerate(sheet_names, 1):
    print(f"\n{'=' * 80}")
    print(f"SHEET #{i}: {sheet_name}")
    print(f"{'=' * 80}")
    
    # Read the sheet
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    
    print(f"\nDimensions: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"\nColumn Names ({len(df.columns)} total):")
    for col in df.columns:
        print(f"  - {col}")
    
    print(f"\nData Types:")
    for col, dtype in df.dtypes.items():
        print(f"  {col}: {dtype}")
    
    print(f"\nFirst 5 Rows Preview:")
    print(df.head().to_string())
    
    print(f"\nLast 5 Rows Preview:")
    print(df.tail().to_string())
    
    print(f"\nBasic Statistics:")
    print(df.describe().to_string())
    
    print(f"\nMissing Values:")
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if len(missing) > 0:
        print(missing.to_string())
    else:
        print("  No missing values!")
    
    print(f"\nUnique Value Counts for Key Columns:")
    # Show unique counts for likely categorical columns
    for col in df.columns:
        if df[col].dtype == 'object' or df[col].nunique() < 50:
            print(f"  {col}: {df[col].nunique()} unique values")
            if df[col].nunique() < 20 and df[col].nunique() > 0:
                try:
                    unique_vals = df[col].dropna().unique()
                    if len(unique_vals) > 0:
                        print(f"    Values: {list(unique_vals)[:20]}")
                except Exception as e:
                    print(f"    (Could not display values: {e})")
    
    print(f"\n{'=' * 80}\n")

print(f"\n{'=' * 80}")
print("ANALYSIS COMPLETE")
print(f"{'=' * 80}")
