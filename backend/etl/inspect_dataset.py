import pandas as pd
from pathlib import Path

PROJECT_ROOT=Path(__file__).resolve().parents[2] # 0 1 2 C:\Users\SOUMADEEP\OneDrive\Desktop\Retail Inteligence Project\dataset\raw

RAW_DATA_FOLDER=PROJECT_ROOT/"dataset"/"raw"

excel_file=list(RAW_DATA_FOLDER.glob("*.xlsx"))

if not excel_file:
    raise FileNotFoundError(
        f"No Excel file present in the {RAW_DATA_FOLDER}"
    )

file_path=excel_file[0]

print("\nExcel file Found")
print(file_path)

#insepct the sheet

excel=pd.ExcelFile(file_path)
print("\nAvaliable sheet")
for sheet in excel.sheet_names:
    print(sheet)

# read the first sheet

df=pd.read_excel(file_path,sheet_name=0)

print("\FIve record")
print(df.head())

print("\nDataset shape")

print(df.shape)

print("\nColumn Name")
print(df.columns.tolist())

print("\nDataset Information")

df.info()

# missing value 
print("\nMissing value")

print(df.isnull().sum())

#check duplicate record

print("\dubplicate")

print(df.duplicated().sum())

