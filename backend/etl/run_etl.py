import logging
import time
from extract import extract_retail_data
from transform import clean_and_transform
from load import load_to_postgres

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s |%(name)s | %(message)s",

)

logger=logging.getLogger("etl_pipeline")

def run_pipeline()->None:
    start_time=time.perf_counter()
    logger.info("....Starting Retail ETL Piepline....")

    try:
        raw_df=extract_retail_data()
        clean_df=clean_and_transform(raw_df,save_csv=True)
        loaded_rows=load_to_postgres(clean_df,table_name="retail_sales",if_exists="replace")
        elapsed=time.perf_counter()-start_time

        logger.info("...ETL pipeline Finished Succesfully | %d rows loaded in %2fsec",
                    loaded_rows,elapsed)


    except Exception as err:
        logger.info(".... ETL Pipeline Failed %s",err)
        raise       

if __name__=="__main__":
    run_pipeline()