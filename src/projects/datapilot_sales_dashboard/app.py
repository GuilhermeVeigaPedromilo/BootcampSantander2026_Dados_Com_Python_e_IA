# Importing utils
from src.projects.datapilot_sales_dashboard.src.utils.read_file import read_csv_file
from src.projects.datapilot_sales_dashboard.src.utils.etl import etl
from src.projects.datapilot_sales_dashboard.src.utils.metrics import *
from projects.datapilot_sales_dashboard.src.print_report import print_report

# Libs
import pandas as pd
import streamlit as st
import os

def app_datapilot():
    print("\nThe programa has been initialized.")
    print("Data Pilot: sales dashboard with LLM embbeded.")

    # ( Extract | Transform | Load )
    if (etl() is False):
        print("Warn: cannot possible continue this process, because steps of the ETL has failed.")
        return

    # Reading data processed
    FILE = "sales_processed.csv"
    SEP = ";"
    DECIMAL = ","
    df = read_csv_file(FILE, SEP, DECIMAL)

    if df is None or df.empty:
        print("Warn: cannot possible continue this process, because there isn't any data to work.")
        return

    print_report(df)

    os.system(
        "python -m streamlit run "
        "src/projects/datapilot_sales_dashboard/src/generate_dashboard.py"
    )

    print("The program has been finished...")