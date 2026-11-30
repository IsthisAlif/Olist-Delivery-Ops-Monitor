from pathlib import Path

import duckdb
import pandas as pd
import plotly.express as px
import streamlit as st

# ---------- Setup ----------
DB_PATH = Path(__file__).resolve().parent.parent / "olist.duckdb"

st.set_page_config(page_title="Olist Delivery Operations Monitor", layout="wide")
st.title("Olist Delivery Operations Monitor")
st.caption("Built on SQL views in DuckDB. Source: Olist Brazilian E-Commerce dataset.")


@st.cache_data
def run_query(sql):
    """Run a SQL query against the database and return a DataFrame (cached)."""
    con = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        return con.execute(sql).df()
    finally:
        con.close()


# ---------- Load data from the views ----------
orders = run_query("""
    SELECT order_id, purchased_at, is_delivered, delivery_days,
           days_vs_estimate, customer_state, item_revenue, avg_review_score
    FROM v_order_summary
""")
orders["month"] = orders["purchased_at"].dt.to_period("M").dt.to_timestamp()

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")

month_options = sorted(pd.to_datetime(orders["month"].unique()))
default_start = pd.Timestamp("2017-01-01")
default_end = pd.Timestamp("2018-08-01")  # Sep-Oct 2018 are partial months

start_month, end_month = st.sidebar.select_slider(
    "Purchase month range",
    options=month_options,
    value=(default_start, default_end),
    format_func=lambda d: d.strftime("%b %Y"),
)

all_states = sorted(orders["customer_state"].dropna().unique())
states = st.sidebar.multiselect("Customer state (empty = all)", all_states)
if not states:
    states = all_states

filtered = orders[
    (orders["month"] >= start_month)
    & (orders["month"] <= end_month)
    & (orders["customer_state"].isin(states))
]
delivered = filtered[filtered["is_delivered"]].copy()

if delivered.empty:
    st.warning("No delivered orders match these filters. Try widening them.")
    st.stop()

delivered["late"] = delivered["days_vs_estimate"] > 0

# ---------- KPI cards ----------
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Orders", f"{len(filtered):,}")
c2.metric("Item revenue", f"R$ {filtered['item_revenue'].sum():,.0f}")
c3.metric("Avg delivery time", f"{delivered['delivery_days'].mean():.1f} days")
c4.metric("Late deliveries", f"{delivered['late'].mean() * 100:.1f}%")
c5.metric("Avg review score", f"{delivered['avg_review_score'].mean():.2f} / 5")

st.caption(
    "Orders and revenue include all statuses. Delivery time, late % and review score "
    "use delivered orders only. Late = delivered after the estimated date."
)

tab1, tab2, tab3, tab4 = st.tabs(
    ["Overview", "Delivery Performance", "Data Quality", "Sellers"]
)

# ---------- Tab 1: Overview ----------
with tab1:
    monthly = (
        filtered.groupby("month")
        .agg(orders=("order_id", "count"), revenue=("item_revenue", "sum"))
        .reset_index()
    )
    left, right = st.columns(2)
    left.plotly_chart(
        px.bar(monthly, x="month", y="orders", title="Orders per month"),
    )
    right.plotly_chart(
        px.line(monthly, x="month", y="revenue", markers=True,
                title="Item revenue per month (R$)"),
    )

# ---------- Tab 2: Delivery Performance ----------
with tab2:
    monthly_del = (
        delivered.groupby("month")
        .agg(
            delivered_orders=("order_id", "count"),
            avg_days=("delivery_days", "mean"),
            pct_late=("late", lambda s: s.mean() * 100),
        )
        .reset_index()
    )
    left, right = st.columns(2)
    left.plotly_chart(
        px.line(monthly_del, x="month", y="pct_late", markers=True,
                title="% of deliveries that arrived late"),
    )
    right.plotly_chart(
        px.line(monthly_del, x="month", y="avg_days", markers=True,
                title="Average delivery time (days)"),
    )

    by_state = (
        delivered.groupby("customer_state")
        .agg(
            delivered_orders=("order_id", "count"),
            pct_late=("late", lambda s: s.mean() * 100),
        )
        .reset_index()
    )
    by_state = by_state[by_state["delivered_orders"] >= 100].sort_values(
        "pct_late", ascending=False
    )
    st.plotly_chart(
        px.bar(by_state, x="customer_state", y="pct_late",
               hover_data=["delivered_orders"],
               title="% late by state (states with 100+ delivered orders)"),
    )

    review = (
        delivered.groupby("late")["avg_review_score"].mean().reset_index()
    )
    review["late"] = review["late"].map({True: "Late", False: "On time"})
    st.plotly_chart(
        px.bar(review, x="late", y="avg_review_score",
               title="Average review score: late vs on-time orders"),
    )

# ---------- Tab 3: Data Quality ----------
with tab3:
    st.subheader("Automated data quality checks")
    st.write("Each check is a SQL query. `0` issues means the check passed.")
    dq = run_query("SELECT * FROM v_data_quality_checks")
    dq["status"] = dq["issues_found"].apply(
        lambda n: "Pass" if n == 0 else "Flagged"
    )
    st.dataframe(
        dq[["category", "check_name", "issues_found", "status", "note"]],
        hide_index=True,
    )

# ---------- Tab 4: Sellers ----------
with tab4:
    st.subheader("Seller performance")
    st.caption("All-time figures. Not affected by the sidebar filters.")
    sellers = run_query("SELECT * FROM v_seller_performance")

    min_orders = st.slider("Minimum delivered orders per seller", 10, 200, 50)
    eligible = sellers[sellers["delivered_orders"] >= min_orders]

    left, right = st.columns(2)
    left.markdown("**Top 10 sellers by revenue**")
    left.dataframe(
        sellers.sort_values("revenue_rank").head(10)[
            ["revenue_rank", "seller_id", "seller_state", "revenue",
             "pct_late", "avg_review_score"]
        ],
        hide_index=True,
    )
    right.markdown(f"**10 slowest sellers (% late, min {min_orders} delivered orders)**")
    right.dataframe(
        eligible.sort_values("pct_late", ascending=False).head(10)[
            ["seller_id", "seller_state", "delivered_orders",
             "pct_late", "avg_review_score"]
        ],
        hide_index=True,
    )

    st.plotly_chart(
        px.scatter(eligible, x="pct_late", y="avg_review_score",
                   size="orders", hover_data=["seller_id", "seller_state"],
                   title="Sellers: late % vs average review score"),
    )

# ---------- To run the app: python -m streamlit run app/streamlit_app.py ----------