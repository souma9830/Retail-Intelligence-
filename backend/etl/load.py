import logging
import sys # provide acess to python system configuraton
from pathlib import Path
import pandas as pd
from sqlalchemy import text

# Ensure backend/app is on sys.path so we can reuse db.database and core.config
APP_DIR = Path(__file__).resolve().parents[1] / "app"
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from db.database import engine  

logger = logging.getLogger(__name__)


def load_to_postgres(df: pd.DataFrame, table_name: str = "retail_sales", if_exists: str = "replace") -> int:
    """ 
    Load transformed DataFrame into PostgreSQL using the shared SQLAlchemy engine.
    Returns the number of rows loaded.
    """
    if df.empty:
        logger.warning("DataFrame is empty. Skipping database load.")
        return 0

    logger.info("Loading %d rows into PostgreSQL table '%s'...", len(df), table_name)

    try:
        # Use a transaction block so partial loads are rolled back on failure
       
        with engine.begin() as connection:
            df.to_sql(
                name=table_name,
                con=connection,
                if_exists=if_exists,
                index=False,
                chunksize=1000,
                method="multi",
            )
            row_count = connection.execute(text(f"SELECT COUNT(*) FROM {table_name}")).scalar_one()

        logger.info("Successfully loaded %d rows into '%s'.", row_count, table_name)
        return int(row_count)

    except Exception as err:
        logger.exception("Database load failed for table '%s': %s", table_name, err)
        raise 

