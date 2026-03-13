import sqlite3
import pandas as pd

#load dataset
df = pd.read_csv("data/sales.csv")

# connect database
conn = sqlite3.connect("database/sales.db")

# insert data into SQL table
df.to_sql('sales', conn, if_exists="replace", index=False)

conn.close()

print('Data inserted into SQL database')
