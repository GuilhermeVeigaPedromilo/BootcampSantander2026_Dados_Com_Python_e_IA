from utils.read_file import read_csv_file
from utils.metrics import *

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


@st.cache_data(show_spinner=False)
def load_metrics(df):
    return {
        "total_orders": orders_total(df),
        "concluded": orders_concluded(df)["count"],
        "cancelled": orders_cancelled(df)["count"],
        "cancellation_rate": cancellation_fee(df),
        "revenue": total_receive(df),
        "avg_ticket": average_ticket(df),
        "clients": unique_clients(df),
        "products_sold": amounts_products_sold(df),
        "revenue_month": receive_per_month(df)
    }


def generate_dashboard(df):

    st.set_page_config(
        page_title="Data Pilot Dashboard",
        page_icon="📊",
        layout="wide"
    )

    st.title("Data Pilot Sales Dashboard")
    st.caption(
        "Business overview of sales performance, cancellations, customers and revenue."
    )

    # ==========================================================
    # SIDEBAR FILTERS
    # ==========================================================

    st.sidebar.header("Filters")

    available_months = sorted(
        df["month"].dropna().unique().tolist()
    )

    selected_months = st.sidebar.multiselect(
        "Months",
        available_months,
        default=available_months
    )

    available_status = sorted(
        df["status"].dropna().unique().tolist()
    )

    selected_status = st.sidebar.multiselect(
        "Status",
        available_status,
        default=available_status
    )

    df_filtered = df.copy()

    if selected_months:
        df_filtered = df_filtered[
            df_filtered["month"].isin(selected_months)
        ]

    if selected_status:
        df_filtered = df_filtered[
            df_filtered["status"].isin(selected_status)
        ]

    metrics = load_metrics(df_filtered)

    # ==========================================================
    # MAIN KPIS
    # ==========================================================

    st.subheader("Orders Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Orders",
        f"{metrics['total_orders']:,}"
    )

    col2.metric(
        "Concluded Orders",
        f"{metrics['concluded']:,}"
    )

    col3.metric(
        "Cancelled Orders",
        f"{metrics['cancelled']:,}"
    )

    col4.metric(
        "Cancellation Rate",
        f"{metrics['cancellation_rate']:.2f}%"
    )

    st.divider()

    # ==========================================================
    # FINANCIAL KPIS
    # ==========================================================

    st.subheader("Financial Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Revenue",
        f"R$ {metrics['revenue']:,.2f}"
    )

    col2.metric(
        "Average Ticket",
        f"R$ {metrics['avg_ticket']:,.2f}"
    )

    col3.metric(
        "Unique Clients",
        f"{metrics['clients']:,}"
    )

    col4.metric(
        "Products Sold",
        f"{metrics['products_sold']:,}"
    )

    st.divider()

    # ==========================================================
    # CHARTS
    # ==========================================================

    chart_col1, chart_col2 = st.columns(2)

    # Revenue trend

    with chart_col1:

        st.subheader("Revenue Trend")

        revenue_month = metrics["revenue_month"]

        fig_revenue = px.line(
            revenue_month,
            x="month",
            y="receive",
            markers=True,
            color_discrete_sequence=["#5B8FF9"]
        )

        fig_revenue.update_layout(
            template="plotly_white",
            xaxis_title="Month",
            yaxis_title="Revenue",
            hovermode="x unified",
            height=450
        )

        st.plotly_chart(
            fig_revenue,
            width='stretch'
        )

    # Order status

    with chart_col2:

        st.subheader("Order Status Distribution")

        status_df = pd.DataFrame(
            {
                "Status": [
                    "Concluded",
                    "Cancelled"
                ],
                "Orders": [
                    metrics["concluded"],
                    metrics["cancelled"]
                ]
            }
        )

        fig_status = px.pie(
            status_df,
            names="Status",
            values="Orders",
            color="Status",
            color_discrete_map={
                "Concluded": "#89C98F",
                "Cancelled": "#F2A6A6"
            }
        )

        fig_status.update_layout(
            height=450
        )

        st.plotly_chart(
            fig_status,
            width='stretch'
        )

    # ==========================================================
    # SECONDARY CHARTS
    # ==========================================================

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        st.subheader("Business Summary")

        summary_df = pd.DataFrame(
            {
                "Metric": [
                    "Unique Clients",
                    "Products Sold"
                ],
                "Value": [
                    metrics["clients"],
                    metrics["products_sold"]
                ]
            }
        )

        fig_summary = px.bar(
            summary_df,
            x="Metric",
            y="Value",
            color="Metric",
            color_discrete_sequence=[
                "#8EC5FC",
                "#A8E6CF"
            ]
        )

        fig_summary.update_layout(
            template="plotly_white",
            showlegend=False,
            height=450
        )

        st.plotly_chart(
            fig_summary,
            width='stretch'
        )

    with chart_col2:

        st.subheader("Orders Funnel")

        funnel_df = pd.DataFrame(
            {
                "Stage": [
                    "Total Orders",
                    "Concluded",
                    "Cancelled"
                ],
                "Value": [
                    metrics["total_orders"],
                    metrics["concluded"],
                    metrics["cancelled"]
                ]
            }
        )

        fig_funnel = go.Figure(
            go.Funnel(
                y=funnel_df["Stage"],
                x=funnel_df["Value"],
                marker=dict(
                    color=[
                        "#5B8FF9",
                        "#89C98F",
                        "#F2A6A6"
                    ]
                )
            )
        )

        fig_funnel.update_layout(
            height=450
        )

        st.plotly_chart(
            fig_funnel,
            width='stretch'
        )

    st.divider()

    # ==========================================================
    # DETAILED TABLE
    # ==========================================================

    st.subheader("Detailed Orders")
    st.dataframe(
         df_filtered.sort_values(
             by=["month", "order_id"]
         ),
         width='stretch',
         hide_index=True
     )
    st.caption(
         f"{len(df_filtered):,} records displayed."
     )

df = read_csv_file(
    "sales_processed.csv",
    ";",
    ","
)
generate_dashboard(df)