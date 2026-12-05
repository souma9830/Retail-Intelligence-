import logging
import pandas as pd
from pathlib import Path

logger=logging.getLogger(__name__)
PROJECT_ROOT=Path(__file__).resolve().parents[2] # 0 1 2
RAW_DATA_FOLDER=PROJECT_ROOT/"dataset"/"raw"

def extract_retail_data(file_name:str="online_retail_II.xlsx",sheet_name:int | str=0)->pd.DataFrame:
    file_path=RAW_DATA_FOLDER/file_name
    if not file_path.exists():
        logger.error("Source File not found %s",file_path)
        raise FileNotFoundError(f"Source file not found {file_path}")
    logger.info("Extracting data from %s (sheet=%s)",file_path.name,sheet_name)
    if file_path.suffix.lower() in {".xlsx",".xls"}:
        df=pd.read_excel(file_path,sheet_name=sheet_name)
    elif file_path.suffix.lower()==".csv":
        df=pd.read_csv(file_path)
    else:
        raise ValueError(f"Unsupported File format {file_path.suffix}")
        
    logger.info("Extraction %d rows and %d columns",len(df),len(df.columns))
    return df
