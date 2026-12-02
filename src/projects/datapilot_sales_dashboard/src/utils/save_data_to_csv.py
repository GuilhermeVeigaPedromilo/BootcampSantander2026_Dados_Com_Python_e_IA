PATH = 'src/projects/datapilot_sales_dashboard/data/'
FILE = 'sales_processed.csv'

def save_data_to_csv(df):
    try:
        if df is None or df.empty:
            raise Exception("Invalid dataframe. It's None or empty.")
        df.to_csv(PATH + FILE, index=False, decimal=",", sep=";")
        print(f"\nSuccess: data processed has been saved at {PATH + FILE}")
        return True
    except FileNotFoundError as err:
        print("\nError: cannot possible to save data. Message: ", err)
        return False
    except Exception as err:
        print("\nError: cannot possible to save data. Message: ", err)
        return False