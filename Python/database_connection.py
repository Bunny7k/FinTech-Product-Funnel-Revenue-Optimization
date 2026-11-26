# Import required libraries
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from getpass import getpass

# Establish database connection and extract data
def load_data():
    engine = create_engine(URL.create(
        drivername="postgresql+psycopg2",
        username="postgres",
        password=getpass("Enter PostgreSQL password: "),
        host="localhost",
        port=5432,
        database="FinTech_Funnel"
    ))

    df = pd.read_sql("SELECT * FROM public.funnel_data", engine)
    engine.dispose()

    print("Database connected successfully!")
    return df