import pandas as pd

PATH = 'src/projects/datapilot_sales_dashboard/data/'

def read_csv_file(file, sep, decimal):
    try:
        df = pd.read_csv(PATH + file, sep=sep, decimal=decimal)
        print("\nTop 10 rows of the file:\n", df.head(10))
        print("\nShape:\n", df.shape)
        print("\nTypes found:\n", df.dtypes)
        return df
    except FileNotFoundError as err:
        print("\nError: The file not found. Message: ", err)
    finally:
        print("\nReading CSV has been finished.")