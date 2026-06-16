from deltalake.writer import write_deltalake
import os

DELTA_LAKE_PATH = "./delta_tables"

def save_to_delta(df, table_name: str):
    """
    Saves a Pandas DataFrame to a local Delta Lake table.
    """
    os.makedirs(DELTA_LAKE_PATH, exist_ok=True)
    table_path = os.path.join(DELTA_LAKE_PATH, table_name)
    write_deltalake(table_path, df, mode="overwrite")
    print(f"Data saved to Delta table at {table_path}")
