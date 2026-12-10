from pathlib import Path
import json

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import requests
from dotenv import load_dotenv

from utils.read_file import read_csv_file
from utils.metrics import *
from api.open_router_nemotron import ask_openrouter


# The .env file is located one directory above this file.
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)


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


def build_ai_context(metrics, selected_months, selected_status):
    """Build a compact, text-serializable context from the active dashboard."""
    monthly_revenue = metrics["revenue_month"]

    if isinstance(monthly_revenue, pd.DataFrame):
        monthly_revenue = monthly_revenue.to_dict(orient="records")

    return {
        "dashboard": "Data Pilot Sales Dashboard",
        "active_filters": {
            "months": [str(month) for month in selected_months],
            "status": [str(status) for status in selected_status]
        },
        "kpis": {
            "total_orders": metrics["total_orders"],
            "concluded_orders": metrics["concluded"],
            "cancelled_orders": metrics["cancelled"],
            "cancellation_rate_percent": metrics["cancellation_rate"],
            "revenue_brl": metrics["revenue"],
            "average_ticket_brl": metrics["avg_ticket"],
            "unique_clients": metrics["clients"],
            "products_sold": metrics["products_sold"]
        },
        "monthly_revenue": monthly_revenue
    }


def render_ai_assistant(metrics, selected_months, selected_status):
    """Render a text-only conversational assistant for the current dashboard view."""
    st.divider()
    st.subheader("AI Data Assistant")
    st.caption(
        "Ask questions about the sales data currently displayed in the dashboard."
    )

    filter_signature = (
        tuple(str(month) for month in selected_months),
        tuple(str(status) for status in selected_status)
    )

    if "ai_filter_signature" not in st.session_state:
        st.session_state.ai_filter_signature = filter_signature
        st.session_state.ai_messages = []
    elif st.session_state.ai_filter_signature != filter_signature:
        st.session_state.ai_filter_signature = filter_signature
        st.session_state.ai_messages = []

    # Display the conversation history.
    for message in st.session_state.ai_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask a question about your sales data...",
        key="ai_chat_input"
    )

    if not prompt:
        return

    st.session_state.ai_messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    context = build_ai_context(
        metrics,
        selected_months,
        selected_status
    )

    system_prompt = f"""
You are the AI Data Assistant of the Data Pilot Sales Dashboard.

Answer questions using only the dashboard context supplied below.

Rules:
- Use only the information contained in the supplied context.
- Do not invent metrics, values, causes, trends, or business facts.
- If the requested information is not available, say so clearly.
- Respect the active filters when interpreting the data.
- Explain calculations when a calculation is needed and the required values exist.
- Answer in the same language as the user's question.
- Format monetary values in Brazilian reais (R$).
- Be clear, concise, and analytical.

Current dashboard context:
{json.dumps(context, ensure_ascii=False, default=str, indent=2)}
"""

    # Keep the most recent conversation turns to limit request size.
    conversation_history = st.session_state.ai_messages[-20:]

    messages = [
        {"role": "system", "content": system_prompt},
        *conversation_history
    ]

    with st.chat_message("assistant"):
        with st.spinner("Analyzing dashboard data..."):
            try:
                answer = ask_openrouter(messages)
                st.markdown(answer)

                st.session_state.ai_messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.Timeout:
                st.error("The request to OpenRouter timed out. Please try again.")

            except requests.exceptions.HTTPError as error:
                response_text = ""
                if error.response is not None:
                    response_text = error.response.text[:1000]
                st.error(
                    "OpenRouter returned an HTTP error. "
                    f"Details: {response_text or str(error)}"
                )

            except requests.exceptions.RequestException as error:
                st.error(f"Could not communicate with OpenRouter: {error}")

            except (ValueError, KeyError, TypeError) as error:
                st.error(f"AI Assistant configuration/response error: {error}")

            except Exception as error:
                st.error(f"Unexpected AI Assistant error: {error}")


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
            width="stretch"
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
            width="stretch"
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
            width="stretch"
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
            width="stretch"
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
        width="stretch",
        hide_index=True
    )

    st.caption(
        f"{len(df_filtered):,} records displayed."
    )

    # ==========================================================
    # AI DATA ASSISTANT
    # ==========================================================

    render_ai_assistant(
        metrics,
        selected_months,
        selected_status
    )


df = read_csv_file(
    "sales_processed.csv",
    ";",
    ","
)

generate_dashboard(df)
