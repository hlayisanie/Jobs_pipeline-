from sqlalchemy import create_engine
import os

def get_engine():
    # Use SQLite database stored in the project folder
    db_path = os.path.join(os.path.dirname(__file__), "pipeline.db")
    url = f"sqlite:///{db_path}"
    engine = create_engine(url)
    return engine
