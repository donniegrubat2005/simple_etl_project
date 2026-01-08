import pyodbc
import pandas as pd
from sqlalchemy import create_engine

# ------------------------------
# STEP 1: CONNECTION SETUP
# ------------------------------
connstr = ("DRIVER={ODBC Driver 18 for SQL Server};"
           "SERVER=localhost\\SQLEXPRESS;"
           "DATABASE=AdventureWorks2022;"
           "UID=sa;"
           "PWD=;"
           "TrustServerCertificate=yes;")

# SQL Server connection
# sql_server_conn = pyodbc.connect(
#     "DRIVER={ODBC Driver 18 for SQL Server};"
#     "SERVER=localhost\\SQLEXPRESS;"
#     "DATABASE=AdventureWorks2022;"
#     "UID=sa;"
#     "PWD=;"
#     "TrustServerCertificate=yes;"
# )

sql_server_conn = pyodbc.connect(connstr)
# PostgreSQL connection using SQLAlchemy
pg_engine = create_engine(
    'postgresql://postgres:admin123@localhost:5432/Adventureworks'
)

# ------------------------------
# STEP 2: EXTRACT DATA
# ------------------------------

print("Extracting data from SQL Server...")
query_person = """
SELECT BusinessEntityID, FirstName, LastName, EmailPromotion
FROM Person.Person
"""
df_person = pd.read_sql(query_person, sql_server_conn)
print(f"Extracted {len(df_person)} rows from Person.Person")

# ------------------------------
# STEP 3: TRANSFORM DATA
# ------------------------------

print("Transforming data...")
# Combine first and last name
df_person['full_name'] = df_person['FirstName'] + ' ' + df_person['LastName']

# Select columns to load
df_person = df_person[['BusinessEntityID', 'full_name', 'EmailPromotion']]

# ------------------------------
# STEP 4: LOAD DATA INTO POSTGRESQL
# ------------------------------

print("Loading data into PostgreSQL...")
df_person.to_sql('Person', pg_engine, if_exists='replace', index=False)

print("ETL completed successfully! Data loaded into PostgreSQL table 'Person'.")
