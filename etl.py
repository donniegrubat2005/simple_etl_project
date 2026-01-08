import os
from dotenv import load_dotenv
import pandas as pd
import pyodbc
from sqlalchemy import create_engine

# Load environment variables
load_dotenv()

sqlserver_conn = pyodbc.connect(os.getenv("SQLSERVER_CONN_STR"))

query = "SELECT TOP 10 * FROM Person.Person"  # Example table
df = pd.read_sql(query, sqlserver_conn)
sqlserver_conn.close()

print("Data extracted from SQL Server:")
print(df.head())

# --- Transform ---
# Example: create full name column
df['FullName'] = df['FirstName'] + ' ' + df['LastName']

# --- Load: PostgreSQL ---
postgres_conn_str = (
    f"postgresql+psycopg2://{os.getenv('POSTGRES_USER')}:"
    f"{os.getenv('POSTGRES_PASSWORD')}@"
    f"{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/"
    f"{os.getenv('POSTGRES_DB')}"
)

engine = create_engine(postgres_conn_str)

# Load into PostgreSQL table (create if not exists)
df.to_sql('Person', engine, if_exists='replace', index=False)
print("Data loaded into PostgreSQL successfully!")
