# Importing utils
from src.projects.datapilot_sales_dashboard.src.utils.read_file import read_csv_file
from src.projects.datapilot_sales_dashboard.src.utils.save_data_to_csv import save_data_to_csv

import pandas as pd

FILE = "sales.csv"
SEP = ","
DECIMAL = "."

def etl():
    # Reading the CSV file and verifying the DataFrame generated - Extraction
    df = read_csv_file(FILE, SEP, DECIMAL)
    
    if df is None or df.empty:
        print("Warn: cannot possible continue this process, because there isn't any data to work.")
        return

    # Preparing data - Transforming
    
    # Translate names in PT-BR to EN
    df = df.rename(columns={"pedido_id": "order_id", 
                            "data": "date",
                            "produto": "product",
                            "categoria": "category",
                            "cliente_id": "client_id",
                            "quantidade": "amount", 
                            "preco_unitario": "unit_price"})

    df['date'] = pd.to_datetime(df['date'], errors='coerce') # Transforming invalid dates in null (NaT)
    df['month'] = df['date'].dt.to_period('M').astype(str) # Adding the Month column: 'yyyy-mm' format 
    df['status'] = df['status'].str.strip().str.lower() # Remove extra blank spaces and keeps lower letters

    df = df.drop_duplicates()
    
    df['receive'] = df['amount'] * df['unit_price']

    # Loading
    print(df.head())
    if (save_data_to_csv(df)):
        return True
    else:
        return False