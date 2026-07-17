import pandas as pd
import sqlite3

# 1. Load the dataset (Replace 'csv_file' with your actual CSV file path)
csv_file = 'fmcg_sales_marketing_profitability_2023_2025.csv'
df = pd.read_csv(csv_file)

# 2. Establish database connection
conn = sqlite3.connect('beverages.db')

# 3. Load into SQLite
df.to_sql('sales', conn, if_exists='replace', index=False)

# 4. Cleanup
conn.close()
print("Database 'beverages.db' created successfully with FMCG dataset.")