import pandas as pd
import sqlite3 as sql
import lxml
from bs4 import BeautifulSoup as bs
from datetime import datetime


url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
log_file = 'code_log.txt'
csv_path = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv'

def log_progress(message):
    format = "%Y-%h-%d-%H:%M:%S"
    now = datetime.now()
    timestamp = now.strftime(format)
    with open(log_file, "a"):
        write(timestamp, ' : ', message, '\n')

def extract(url, table_index):
    tables = pd.read_html(url)
    table = tables[table_index]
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

    df['Market_cap(EUR)'] = df.iloc[:,2] * EUR
    df['Market_cap(GBP)'] = df.iloc[:,2] * GBP
    df['Market_cap(INR)'] = df.iloc[:,2] * INR
    return df

df = extract(url, 1)
df = transform(df, csv_path)
print(df)
