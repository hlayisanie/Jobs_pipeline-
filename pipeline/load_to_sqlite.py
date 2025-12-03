import pandas as pd
from utils import get_engine
import os

def load_csv_to_sqlite(file_path, table_name):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(file_path)

    engine = get_engine()

    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print(f"Loaded {table_name} into SQLite successfully!")

if __name__ == "__main__":
    base = "data"

    load_csv_to_sqlite(os.path.join(base, "offerzen_jobs_history_clean.csv"), "jobs_history")
    load_csv_to_sqlite(os.path.join(base, "offerzen_jobs_current.csv"), "jobs_current")
