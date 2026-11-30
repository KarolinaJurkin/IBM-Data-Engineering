import pandas as pd
import sqlite3 as sql
import lxml
from bs4 import BeautifulSoup as bs
from datetime import datetime


def log_progress(message):
    format = "%Y-%h-%d-%H:%M:%S"
    now = datetime.now()
    timestamp = now.strftime(format)
    with open(log_file, "a") as f:
        f.write(timestamp + ' : ' + message + '\n')

def extract(url, table_index):
    tables = pd.read_html(url)
    table = tables[table_index]
    
    table = table.rename(
        columns = {
            'Market cap (US$ billion)':
            'MC_USD_Billion'
        }
    )
    return table

def transform(df, csv_path):
    exchange = pd.read_csv(csv_path)
    EUR = exchange.loc[
        exchange['Currency'] == 'EUR',
        'Rate'
    ].iloc[0]
    GBP = exchange.loc[
        exchange['Currency'] == 'GBP',
        'Rate'
    ].iloc[0]
    INR = exchange.loc[
        exchange['Currency'] == 'INR',
        'Rate'
    ].iloc[0]

    df['MC_EUR_Billion'] = round(df.iloc[:,2] * EUR, 2)
    df['MC_GBP_Billion'] = round(df.iloc[:,2] * GBP, 2)
    df['MC_INR_Billion'] = round(df.iloc[:,2] * INR, 2)

    return df

def load_to_csv(df, path):
    df.to_csv(path, index = False)

def load_to_db(conn, df, db_name, table_name):
    df.to_sql(table_name, conn, if_exists = 'replace', index = False)


def run_query(conn, db_name, query):
        df = pd.read_sql(query, conn)
        print(df)
        return df

url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
log_file = 'code_log.txt'
csv_path = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv'
csv_output = './Largest_banks_data.csv'
database_name = 'Banks.db'
table_name = 'Largest_banks'

log_progress('Preliminaries complete. Initiating ETL process')

df = extract(url, 1)

log_progress('Data extraction complete. Initiating Transformation process')

df = transform(df, csv_path)

log_progress('Data transformation complete. Initiating Loading process')

load_to_csv(df, csv_output)

log_progress('Data saved to CSV file')

conn = sql.connect(database_name)

log_progress('SQL Connection initiated')

load_to_db(conn, df, database_name, table_name)

log_progress('Data loaded to Database as a table, Executing queries')

run_query(conn, database_name, f"select * from {table_name} limit 5")

log_progress('Process Complete')

conn.close()

log_progress('Server Connection closed')


