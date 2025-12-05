import pyodbc
import pandas as pd
from sqlalchemy import create_engine

# 1. Extract from SQL Server
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=AdventureWorks2022;"
    "UID=sa;"
    "PWD=;"
    "TrustServerCertificate=yes;"
   
    
)

query = "SELECT BusinessEntityID, EmailAddressID, EmailAddress, rowguid, ModifiedDate FROM Person.EmailAddress;"
df = pd.read_sql(query, conn)

# 2. Transform
# df['FullName'] = df['FirstName'] + ' ' + df['LastName']
df = df[['BusinessEntityID', 'EmailAddressID', 'EmailAddress', 'rowguid', 'ModifiedDate']]

# 3. Load into PostgreSQL
engine = create_engine("postgresql://postgres:messiah@localhost:5432/Adventureworks")
df.to_sql("Person.EmailAddress", engine, if_exists="replace", index=False)

print("ETL completed successfully!")