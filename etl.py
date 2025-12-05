import pyodbc
import os
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine

load_dotenv()

# 1. Extract from SQL Server
conn = pyodbc.connect(
    f"DRIVER={{{os.getenv('SQL_SERVER_DRIVER')}}};"
    f"SERVER={os.getenv('SQL_SERVER_HOST')};"
    f"DATABASE={os.getenv('SQL_SERVER_DB')};"
    f"UID={os.getenv('SQL_SERVER_USER')};"
    f"PWD={os.getenv('SQL_SERVER_PASSWORD')};"
    f"TrustServerCertificate={os.getenv('SQL_SERVER_TRUST_CERT')};"
)

query = "SELECT BusinessEntityID, EmailAddressID, EmailAddress, rowguid, ModifiedDate FROM Person.EmailAddress;"
df = pd.read_sql(query, conn)

# 2. Transform

# df['FullName'] = df['FirstName'] + ' ' + df['LastName']
df = df[['BusinessEntityID', 'EmailAddressID',
         'EmailAddress', 'rowguid', 'ModifiedDate']]

# 3. Load into PostgreSQL

POSTGRES_DATABASE_URL = (
    f"postgresql+psycopg2://{os.getenv('POSTGRES_USER')}:"
    f"{os.getenv('POSTGRES_PASSWORD')}@{os.getenv('POSTGRES_HOST')}:"
    f"{os.getenv('postgres_PORT')}/{os.getenv('POSTGRES_DB')}"
)
engine = create_engine(POSTGRES_DATABASE_URL)
df.to_sql("Person.EmailAddress", engine, if_exists="replace", index=False)

print("ETL completed successfully!")
