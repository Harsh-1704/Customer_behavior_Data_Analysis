import pandas as pd
import pyodbc
from sqlalchemy import create_engine
from urllib.parse import quote_plus

def get_engine():
    connection_string = quote_plus(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\SQLEXPRESS;"
        "DATABASE=master;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    engine = create_engine(
        f"mssql+pyodbc:///?odbc_connect={connection_string}"
    )

    print("Database connection established successfully!")

    return engine


