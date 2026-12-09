"""Explore Olist sales, payments and delivery performance with Streamlit."""
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Olist | E-commerce Analytics", page_icon="📊", layout="wide")

@st.cache_data
def load_summary():
    return json.loads((ROOT / "data" / "summary.json").read_text(encoding="utf-8"))

def money(value):
    return "—" if value is None else f"R$ {value:,.2f}"

def number(value, suffix=""):
    return "—" if value is None else f"{value:,.2f}{suffix}"

def frame(rows, label, value):
    df = pd.DataFrame(rows, columns=[label, value])
    df[label] = df[label].astype(str).str.replace("_", " ", regex=False)
    return df.dropna(subset=[value])

def bar(rows, label, value, horizontal=True):
    df = frame(rows, label, value)
    if horizontal:
        fig = px.bar(df.sort_values(value), x=value, y=label, orientation="h")
    else:
        fig = px.bar(df, x=label, y=value)
    fig.update_traces(marker_color="#0e9f91", hovertemplate=None)
    fig.update_layout(height=340, margin=dict(l=10,r=10,t=10,b=10), showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

data = load_summary()
st.sidebar.title("Olist Analytics")
year = st.sidebar.selectbox("Purchase year", ["All", "2016", "2017", "2018"], format_func=lambda y: "All years" if y == "All" else y)
st.sidebar.caption("Historical Brazilian marketplace data • BRL")
st.sidebar.info("2016 and 2018 are partial calendar years. Compare them with care.")
d = data[year]
orders, sales, payments, average, days, late, rating, delivered = d["kpi"]

st.title("E-commerce performance dashboard")
st.caption("Olist marketplace | Sales, customer experience and delivery operations | 2016–2018")
st.markdown("Explore the relationship between what customers buy, how they pay and how quickly orders reach them.")
for group in [
    [("Orders", f"{orders:,}"), ("Item sales", money(sales)), ("Recorded payments", money(payments)), ("Average paid order", money(average))],
    [("Delivered orders", number(delivered, "%")), ("Mean delivery time", number(days, " days")), ("Late deliveries", number(late, "%")), ("Average review", number(rating, " / 5"))],
]:
    for col, (label, value) in zip(st.columns(4), group):
        col.metric(label, value)

st.caption("Item sales exclude freight. Payments include all order statuses and are not net revenue.")
sales_tab, payment_tab, delivery_tab, quality_tab = st.tabs(["Sales", "Payments", "Delivery & reviews", "Data quality"])

with sales_tab:
    st.subheader("Monthly item sales")
    df = frame(d["monthly"], "Month", "Item sales (BRL)")
    df["Month"] = pd.to_datetime(df["Month"], format="%Y-%m")
    fig = px.line(df.sort_values("Month"), x="Month", y="Item sales (BRL)", markers=True)
    fig.update_traces(line_color="#0e9f91")
    fig.update_layout(height=340, margin=dict(l=10,r=10,t=10,b=10))
    st.plotly_chart(fig, use_container_width=True)
    left, right = st.columns(2)
    with left:
        st.subheader("Leading product categories")
        bar(d["categories"], "Category", "Item sales (BRL)")
    with right:
        st.subheader("Leading customer states")
        bar(d["states"], "State", "Item sales (BRL)")
    st.subheader("São Paulo city")
    for col, (label, value) in zip(st.columns(3), [
        ("Average item price", money(d["sp"][0])),
        ("Average paid order", money(d["sp"][1])),
        ("Orders", f'{d["sp"][2]:,}')
    ]):
        col.metric(label, value)

with payment_tab:
    left, right = st.columns(2)
    with left:
        st.subheader("Recorded payments by method")
        bar(d["payments"], "Method", "Payment value (BRL)")
    with right:
        st.subheader("Weekday versus weekend")
        bar(list(zip(["Weekday", "Weekend"], d["week"])), "Day type", "Payment value (BRL)")
        st.caption("Totals are not adjusted for the different number of weekdays and weekend days.")
    st.subheader("Five-star orders by payment method")
    bar(d["five"], "Method", "Distinct orders")
    st.caption("An order can use more than one payment method, so these counts may overlap.")

with delivery_tab:
    st.subheader("Delivery duration by review score")
    bar(d["reviews"], "Review score", "Mean days", horizontal=False)
    st.metric("Pet shop orders: mean delivery time", number(d["pet"], " days"))
    st.info("Longer delivery times can coincide with lower ratings. This is an observed association, not proof that delays alone cause poor reviews.")

with quality_tab:
    st.subheader("Records included in each calculation")
    counts = pd.DataFrame({
        "Metric": ["Orders with payments", "Valid delivered durations", "Valid promised-date comparisons", "Orders with a latest review"],
        "Included orders": d["coverage"],
    })
    counts["Coverage (%)"] = (100 * counts["Included orders"] / orders).round(2)
    st.dataframe(counts, hide_index=True, use_container_width=True)
    st.markdown("""
- Payments and item prices are aggregated separately by order to prevent duplicate totals.
- The latest review is retained when an order has multiple reviews.
- Delivery time measures purchase to customer delivery, excluding negative or missing durations and orders not marked delivered.
- Late delivery means the actual delivery date is after the estimated delivery date.
- Missing observations are excluded from the relevant averages.
""")
    st.download_button("Download selected year's summary (JSON)", json.dumps(d, indent=2), file_name=f"olist_{year}.json", mime="application/json")

st.divider()
st.caption("Educational portfolio redevelopment of an original group training project, with AI-assisted Python development. Source: Olist Brazilian E-Commerce Public Dataset (CC BY-NC-SA 4.0).")
