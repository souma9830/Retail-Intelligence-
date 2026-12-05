import logging
from pathlib import Path
import pandas as pd

logger=logging.getLogger(__name__)
PROJECT_ROOT=Path(__file__).resolve().parents[2] 

PROCESS_DATA_DIR=PROJECT_ROOT/"dataset"/"processed"

def clean_and_transform(df:pd.DataFrame, save_csv:bool=True)->pd.DataFrame:
    initial_rows=len(df)
    logger.info("Starting transform on %d raw rows",initial_rows)

    df=df.copy()

    df.columns=(
        df.columns.astype(str).str.strip().str.lower().str.replace(" ","_",regex=False)
    )

    df=df.dropna(subset=["invoice","stockcode","description","invoicedate"])
    df["invoice"]=df["invoice"].astype(str).str.strip()
    df=df[~df["invoice"].str.startswith("C")]
    df["quantity"]=pd.to_numeric(df["quantity"],errors="coerce") # if not find any number pandas replace it with NaN
    df["price"]=pd.to_numeric(df["price"],errors="coerce")
    df=df.dropna(subset=["quantity","price"])
    df = df[(df["quantity"] > 0) & (df["price"] > 0)]

    df["invoicedate"] = pd.to_datetime(df["invoicedate"], errors="coerce")
    df = df.dropna(subset=["invoicedate"])
    df["description"] = df["description"].astype(str).str.strip()
    df["country"] = df["country"].fillna("Unknown").astype(str).str.strip()

    if "customer_id" in df.columns:
        df["customer_id"] = pd.to_numeric(df["customer_id"], errors="coerce").astype("Int64")#pandas nullable integer type  pd.NA

    df = df.drop_duplicates()
    df["total_amount"] = (df["quantity"] * df["price"]).round(2) #50.55

    if save_csv:
        PROCESS_DATA_DIR.mkdir(parents=True, exist_ok=True)
        output_path = PROCESS_DATA_DIR / "clean_retail_sales.csv"
        df.to_csv(output_path, index=False)
        logger.info("Saved clean dataset to %s", output_path)

    return df