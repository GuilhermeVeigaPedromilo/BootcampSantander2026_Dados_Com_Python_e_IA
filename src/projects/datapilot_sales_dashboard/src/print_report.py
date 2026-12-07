from src.projects.datapilot_sales_dashboard.src.utils.metrics import *

def print_report(df):
    orders = orders_concluded(df)
    cancelled = orders_cancelled(df)

    print("\nReport Created")

    print(
        f"\nOrders concluded (qty): {orders['count']}",
        "\nData:\n",
        orders["orders"]
    )

    print(
        f"\nOrders cancelled (qty): {cancelled['count']}",
        "\nData:\n",
        cancelled["orders"]
    )

    print(
        f"\nTotal orders: {orders_total(df)}"
    )

    print(
        f"\nTotal receive: {total_receive(df):,.2f}"
    )

    print(
        f"\nAmount products sold: {amounts_products_sold(df)}"
    )

    print(
        f"\nUnique clients: {unique_clients(df)}"
    )

    print(
        f"\nAverage ticket: {average_ticket(df):,.2f}"
    )

    print(
        f"\nCancellation fee: {cancellation_fee(df):.2f}%"
    )

    print(
        "\nReceive per month:\n",
        receive_per_month(df)
    )