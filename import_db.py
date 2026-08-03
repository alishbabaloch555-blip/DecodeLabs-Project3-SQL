import pandas as pd
import sqlite3
pd.set_option('display.max_rows', None)     
pd.set_option('display.max_columns', None)

# 1. Load the CSV file
df = pd.read_csv('Data.csv')

# 2. Create the SQLite database and table named 'ecommerce_transactions'
conn = sqlite3.connect('ecommerce.db')
df.to_sql('ecommerce_transactions', conn, if_exists='replace', index=False)
conn.close()

print("Database created successfully!")
conn = sqlite3.connect('ecommerce.db')
df_result = pd.read_sql('SELECT * FROM ecommerce_transactions ', conn)
print(df_result)
conn.close()