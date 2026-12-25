"""Interactive historical-sales dashboard."""

from datetime import date
from pathlib import Path

import streamlit as st

from dashboard_data import daily_revenue, filter_sales, load_sales, product_revenue, sales_summary

DATA_FILE = Path(__file__).with_name("sample_sales.csv")

st.set_page_config(page_title="Historical Sales Dashboard", layout="wide")
st.title("Historical Sales Dashboard")
st.caption("Interactive sales view for the internship project")

try:
    sales = load_sales(DATA_FILE)
except ValueError as error:
    st.error(str(error))
    st.stop()

with st.sidebar:
    st.header("Filters")
    region = st.selectbox("Region", ["All", *sorted(sales["region"].unique())])
    product = st.selectbox("Product", ["All", *sorted(sales["product"].unique())])
    date_range = st.date_input("Date range", value=(sales["date"].min().date(), sales["date"].max().date()))

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
elif isinstance(date_range, date):
    start_date = end_date = date_range
else:
    st.info("Choose a start and end date to view the sales period.")
    st.stop()
if start_date > end_date:
    st.error("The start date must be on or before the end date.")
    st.stop()

filtered = filter_sales(sales, region=region, product=product, start=start_date, end=end_date)
st.subheader("Selected period")
if filtered.empty:
    st.info("No sales match these filters.")
    st.stop()
summary = sales_summary(filtered)
first, second, third = st.columns(3)
first.metric("Revenue", f"${summary['revenue']:,.2f}")
second.metric("Units", f"{summary['units']:,}")
third.metric("Orders", f"{summary['orders']:,}")

left, right = st.columns(2)
with left:
    st.subheader("Revenue over time")
    st.line_chart(daily_revenue(filtered))
with right:
    st.subheader("Revenue by product")
    st.bar_chart(product_revenue(filtered))
st.dataframe(filtered, use_container_width=True, hide_index=True)
