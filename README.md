# Bootcamp Santander 2026 Data With Python and AI

<img src="./public/images/banner.png">

---

## Description
This repository are projects and examples made during the bootcamp and certificates reached.

## How can I run any or all contents?
If you wanna execute any or all programs, you need to have the python installed in your machine. Open the terminal at the root folder this projet and use this command to discover if you have the Python installed:

```py
python --version
```

Output expected:
```Shell
Python 3.14.6
```

Then, you can run the guide program this bootcamp:

```Shell
python main.py
```

Or, if you wanna run any specif program, use this command (replace $program_name by program name):

```Shell
python $program_name.py
```

## Special libs used

This content has used libs as:
- **NumPy:** numeric computing and arrays.
- **Pandas:** data and table manipulation.
- **Matplotlib:** graphic creation.
- **SQLite3:** local database in special text file.
- **Seaborn:** chart creation.
- **Streamlit:** generate interactive dashboards.
- **Plotly:** generate special charts.
- **Dotenv:** used to manage environment variables.

## Examples

### Working with Files and External Data in Python

- #### Working with Files
    In this program, I create a management files sort .txt, .csv and .json. Execute the program with `python main.py` and then access `Access examples` > Choose an option to run programs via terminal. Access the source code of those programs [here!](./src/examples/files/)

- #### Working with API Integrations
    In this example, I create a program with API integration to search data in *Brasil API* about exchange with BRL currency. Execute the program with `python .\src\examples\apis\apiIntegration.py` or execute `python main.py` and then access `Access examples` > `4- API Integration (Brasil API)`. Access the source code of those programs [here!](./src/examples/apis/apiIntegration.py)

- #### Working with SQLite3 database:
    In this example, we can use a sqlite database to insert and select data of products. Execute the program with `python .\src\examples\databases\db_products` or execute `python main.py` and then access `Access examples` > `5- SQLite3 database integration`. Access the source code of those programs [here!](./src/examples/databases/db_products.py)

### Working with Data Analytcs Libs:

- #### Using NumPy lib:
    In this example, we can use a NumPy to assembly an array. Execute the program with `python .\src\examples\data_analytcs_libs\numpy_example.py` or execute `python main.py` and then access `Access examples` > `6- Using Data Analytcs Libs` > `1- NumPy Example`. Access the source code of those program [here!](./src/examples/data_analytcs_libs/numpy_example.py)

- #### Using Pandas lib:
    In this example, we can use a vector of dictionaries to create a Data Frame with Pandas. Execute the program with `python .\src\examples\data_analytcs_libs\pandas_example.py` or execute `python main.py` and then access `Access examples` > `6- Using Data Analytcs Libs` > `2- Pandas Example`. Access the source code of those program [here!](./src/examples/data_analytcs_libs/pandas_example.py)

- #### Using Matplotlib lib:
    In this example, we can use a vector of dictionaries to create a graph with Matplotlib. Execute the program with `python .\src\examples\data_analytcs_libs\matplotlib_example.py` or execute `python main.py` and then access `Access examples` > `6- Using Data Analytcs Libs` > `3- Matplotlib Example`. Access the source code of those program [here!](./src/examples/data_analytcs_libs/matplotlib_example.py)

### Data Manipulation:

- #### Products Data Manipulation:
    In this example, we use NumPy, Pandas and Matplotlib to do data manipulation of products. Execute the program with `python .\src\examples\data_manipulation\products_manipulation.py` or execute `python main.py` and then access `Access examples` > `7- Product data manipulation`. Access the source code of those program [here!](./src/examples/data_manipulation/products_manipulation.py)

### Automation:

- #### Pipeline to Tips Per Day Report:
    In this example, we do a sample pipeline to create a report as CSV file of tips per day from ecommerce dataset API. Execute the program with `python .\src\examples\automation\pipeline_example.py` or execute `python main.py` and then access `Access examples` > `8- Tips per Day Report (Pipeline)`. Access the source code of those program [here!](./src/examples/automation/pipeline_example.py)

### Charts:

- #### Basic Charts:
    In this example, we do a sample scatter chart. Execute the program with `python .\src\examples\charts\basic_charts.py` or execute `python main.py` and then access `Access examples` > `9- Charts` > `1- Basic Charts`. Access the source code of those program [here!](./src/examples/charts/basic_charts.py)

- #### Static Charts:
    In this example, we do a sample scatter chart. Execute the program with `python .\src\examples\charts\static_charts.py` or execute `python main.py` and then access `Access examples` > `9- Charts` > `2- Static Charts`. Access the source code of those program [here!](./src/examples/charts/static_charts.py)

- #### Interactive Charts:
    In this example, we do a sample scatter chart. Execute the program with `python .\src\examples\charts\interactive_charts.py` or execute `python main.py` and then access `Access examples` > `9- Charts` > `3- Interactive Charts`. Access the source code of those program [here!](./src/examples/charts/interactive_charts.py)

### Dashboards:

- #### Dashboard based on Ecommerce:
    In this example, we do a sample dashboard based on an ecommerce dataset. Execute the program with `python .\src\examples\dashboards\ecommerce.py` or execute `python main.py` and then access `Access examples` > `10- Dashboard`. Access the source code of those program [here!](./src/examples/dashboards/ecommerce.py)

### Models in Data Science

- #### Regression:
    In this example, we train a regression model based on dataset of house's values and info. Furthermore, we generate a scatter chart with the title: Data Waste vs Predict Values. Result:

    <img src="./src/examples/models_in_data_science/Regression_Example.png" alt="Data Waste vs Predict Values chart">

    Execute the program with `python .\src\examples\models_in_data_science\regression_example.py` or execute `python main.py` and then access `Access examples` > `11- Models in Data Science` > `1- Regression`. Access the source code of those program [here!](./src/examples/models_in_data_science/regression_example.py)

- #### Classification:
    In this example, we train a classification model based on dataset of house's values and info. Furthermore, we generate a heatmap chart with the title: Confusion Matrix. Result:

    <img src="./src/examples/models_in_data_science/Classification_Example.png" alt="Confusion Matrix chart">

    Execute the program with `python .\src\examples\models_in_data_science\classification_example.py` or execute `python main.py` and then access `Access examples` > `11- Models in Data Science` > `2- Classification`. Access the source code of those program [here!](./src/examples/models_in_data_science/classification_example.py)

## Projects

### Anomalies in bank transactions

<img src="./src/projects/anomalies_bank_transaction/Roc and Precision-Recall Curve.png" alt="Roc and Precision-Recall Curve chart of model created">

- #### Description:
    In this project, we've worked on anomalies and errors verification in bank transactions. For this, we're using a dataset focused on parameters and values of transactions with credit card.

- #### Source code:
    Open the source code of this project [here!](./src/projects/anomalies_bank_transaction/app.py) Or if you rather access manually, it's at the follow directory: `./src/projects/anomalies_bank_transaction/app.py`.

- #### Running this application:
    You may run this application of different ways:
    1. Execute the command `python main.py` and then access `Projects` > `Anomalies in Bank Transaction`.
    2. Execute the command `python ./src/projects/anomalies_bank_transaction/app.py` to run directly.

### Data Pilot: sales dashboard with LLM embbeded

<img src="./src/projects/datapilot_sales_dashboard/docs/dashboard1.png" alt="KPIs of the dashboard">

---

<img src="./src/projects/datapilot_sales_dashboard/docs/dashboard2.png" alt="Charts of the dashboard">

---

<img src="./src/projects/datapilot_sales_dashboard/docs/dashboard3.png" alt="LLM chat inside of the dashboard">

- #### Description:
    In this project, we've worked on dashboard with Streamlit and LLM embbeded based on source data of the sales CSV file. For this, it was necessary build a pipeline to extract, transform and loading (ETL) data.

- #### Source code:
    Open the source code of this project [here!](./src/projects/datapilot_sales_dashboard/) Or if you rather access manually, it's at the follow directory: `./src/projects/datapilot_sales_dashbpard/`.

- #### Running this application:
    1. Create an account at the [Open Router](https://openrouter.ai) and access this model to generate an API KEY of the model: [nvidia/nemotron-3.5-super-vl:free](https://openrouter.ai/nvidia/nemotron-3.5-super-vl:free?view=api#providers).

    2. Create a `.env` file in this [directory](./src/projects/datapilot_sales_dashboard/) with the follow content:
    
    ```env
    OPENROUTER_API_KEY= $variable_value
    ```

    3. You must run this command to add "stream": true to your request body to receive responses as server-sent events:
    
    ```Shell
        curl -N https://openrouter.ai/api/v1/chat/completions \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer $OPENROUTER_API_KEY" \
        -d '{
            "model": "nvidia/nemotron-3.5-super-vl:free",
            "stream": true,
            "messages": [
                {"role": "user", "content": "Hello"}
            ]
        }'
    ```

    4. You may run this application:
        - Executing the command `python main.py` and then access `Projects` > `2- Data Pilot: sales dahsboard with LLM embbeded`.

    5. If you need more data about this LLM, access this text file to know about: [LLMs.txt](./src/projects/datapilot_sales_dashboard/docs/LLMs.txt)

## Conclusion

<img src="./public/images/certificate.png" alt="Certificate picture">

---

## References

Brasil API. **Brasil API**. Available at: https://brasilapi.com.br/. Accessed on: 16 Nov. 2026.

JÚNIOR, Venilton Falvo. **Potencializando Seus Estudos e Carreira com IA (Chatbots, Copilots e Agentes)**. Digital Innovation One, 2026. Available at: https://github.com/digitalinnovationone/potencializando-estudos-carreira-com-ia. Accessed on: 11 Nov. 2026.