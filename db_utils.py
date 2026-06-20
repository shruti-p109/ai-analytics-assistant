# database connection + execution
from sqlalchemy import create_engine
import pandas as pd

def get_engine():
    return create_engine("sqlite:///db.sqlite")

def run_query(query):
    try:
        engine = get_engine()
        return pd.read_sql(query, engine), None
    except Exception as e:
        return None, str(e)