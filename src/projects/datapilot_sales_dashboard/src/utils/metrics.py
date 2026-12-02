def orders_concluded(df):

    orders = df[df['status'] == 'concluido'].copy()

    return {
        "orders": orders,
        "count": len(orders)
    }


def total_receive(df):

    valid_receives = orders_concluded(df)

    return float(
        valid_receives["orders"]["receive"].sum()
    )


def orders_total(df):

    return df['order_id'].nunique()


def orders_cancelled(df):

    cancelled = df[df['status'] == 'cancelado'].copy()

    return {
        "orders": cancelled,
        "count": cancelled['order_id'].nunique()
    }


def amounts_products_sold(df):

    return orders_concluded(df)["orders"]["amount"].sum()


def unique_clients(df):

    return orders_concluded(df)["orders"]["client_id"].nunique()


def average_ticket(df):

    orders = orders_concluded(df)

    if orders["count"] != 0:
        return total_receive(df) / orders["count"]

    return 0.00


def cancellation_fee(df):

    total = df['order_id'].nunique()

    cancelled = df.loc[
        df['status'] == 'cancelado',
        'order_id'
    ].nunique()

    return (cancelled / total * 100) if total else 0.0

def receive_per_month(df):
    valid_orders = orders_concluded(df)
    return (
        valid_orders["orders"].groupby('month', as_index=False)['receive'].sum().sort_values('month')
    )