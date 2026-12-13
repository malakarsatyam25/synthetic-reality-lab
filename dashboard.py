import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Synthetic Reality Lab | Retail Analytics",
    page_icon="📊",
    layout="wide"
)

# =====================================================
# 2. PATHS AND DATA LOADING
# =====================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"


@st.cache_data
def load_csv(filename):
    path = DATA_DIR / filename

    if not path.exists():
        return pd.DataFrame()

    return pd.read_csv(path)


@st.cache_data
def load_orders():
    df = load_csv("orders.csv")

    if not df.empty and "order_date" in df.columns:
        df["order_date"] = pd.to_datetime(
            df["order_date"],
            errors="coerce"
        )

    return df


orders = load_orders()
customers = load_csv("customers.csv")
stores = load_csv("stores.csv")
payments = load_csv("payments.csv")
returns = load_csv("returns.csv")
shipments = load_csv("shipments.csv")
promotions = load_csv("promotions.csv")

# =====================================================
# 3. PROFESSIONAL HEADER
# =====================================================

st.title("📊 Synthetic Reality Lab")
st.markdown(
    "### Retail Business Intelligence Dashboard"
)

st.caption(
    "Explore order trends, customer activity, store performance "
    "and promotion usage."
)

st.divider()

# =====================================================
# 4. VALIDATE DATA
# =====================================================

required_columns = {
    "order_id",
    "customer_id",
    "store_id",
    "order_date"
}

if orders.empty:
    st.error(
        "Orders dataset not found. Check data/processed/orders.csv."
    )
    st.stop()

missing_columns = required_columns - set(orders.columns)

if missing_columns:
    st.error(f"Missing columns: {sorted(missing_columns)}")
    st.stop()

valid_dates = orders["order_date"].dropna()

if valid_dates.empty:
    st.error("No valid order dates are available.")
    st.stop()

# =====================================================
# 5. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("🎛️ Dashboard Filters")

min_date = valid_dates.min().date()
max_date = valid_dates.max().date()

date_range = st.sidebar.date_input(
    "Order date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

date_filtered = orders[
    orders["order_date"].dt.date.between(
        start_date,
        end_date
    )
].copy()

available_stores = sorted(
    date_filtered["store_id"].dropna().unique().tolist()
)

store_options = ["All Stores"] + available_stores

selected_store = st.sidebar.selectbox(
    "Select a store",
    options=store_options,
    format_func=lambda value: (
        str(value) if value == "All Stores"
        else f"Store {value}"
    )
)

if selected_store != "All Stores":
    filtered_orders = date_filtered[
        date_filtered["store_id"] == selected_store
    ].copy()
else:
    filtered_orders = date_filtered.copy()

st.sidebar.divider()

if st.sidebar.button("Reset Filters"):
    st.rerun()

st.sidebar.caption(
    "Choose a date range and optionally focus on one store."
)

# =====================================================
# 6. KPI CARDS
# =====================================================

st.header("📌 Business Overview")

total_orders = filtered_orders["order_id"].nunique()

unique_customers = filtered_orders["customer_id"].nunique()

active_stores = filtered_orders["store_id"].nunique()

k1, k2, k3 = st.columns(3)

k1.metric(
    "🛒 Total Orders",
    f"{total_orders:,}"
)

k2.metric(
    "👥 Unique Customers",
    f"{unique_customers:,}"
)

k3.metric(
    "🏪 Stores with Orders",
    f"{active_stores:,}"
)

st.caption(
    "Metrics reflect the selected date range and store filter. "
    "Order counts use distinct order IDs."
)

st.divider()

# =====================================================
# 7. MONTHLY ORDER TRENDS
# =====================================================

st.header("📈 Order Trends")

if not filtered_orders.empty:

    monthly = (
        filtered_orders
        .dropna(subset=["order_date"])
        .assign(
            month=lambda df: (
                df["order_date"].dt.to_period("M").dt.to_timestamp()
            )
        )
        .groupby("month")["order_id"]
        .nunique()
        .reset_index(name="total_orders")
        .sort_values("month")
    )

    if not monthly.empty:

        fig_monthly = px.line(
            monthly,
            x="month",
            y="total_orders",
            markers=True,
            title="Monthly Order Activity",
            labels={
                "month": "Month",
                "total_orders": "Number of Orders"
            },
            template="plotly_white"
        )

        fig_monthly.update_layout(
            hovermode="x unified",
            margin=dict(l=20, r=20, t=60, b=20)
        )

        st.plotly_chart(
            fig_monthly,
            use_container_width=True
        )

        # Check whether the first or last month is partial.
        # A month is treated as partial if the dataset does not
        # contain records for every calendar day in that month.
        first_month = monthly["month"].min()
        last_month = monthly["month"].max()

        first_month_end = (
            first_month + pd.offsets.MonthEnd(0)
        ).date()

        last_month_end = (
            last_month + pd.offsets.MonthEnd(0)
        ).date()

        first_month_dates = filtered_orders.loc[
            filtered_orders["order_date"].dt.to_period("M")
            == first_month.to_period("M"),
            "order_date"
        ].dt.date

        last_month_dates = filtered_orders.loc[
            filtered_orders["order_date"].dt.to_period("M")
            == last_month.to_period("M"),
            "order_date"
        ].dt.date

        if (
            first_month_dates.min() != first_month.date()
            or first_month_dates.max() != first_month_end
        ):
            st.info(
                "The first month may be incomplete. "
                "Interpret its order count carefully."
            )

        if (
            last_month_dates.min() != last_month.date()
            or last_month_dates.max() != last_month_end
        ):
            st.info(
                "The last month may be incomplete. "
                "Interpret its order count carefully."
            )

    else:
        st.info("No monthly order data is available.")

else:
    st.info("No orders match the selected filters.")

st.divider()

# =====================================================
# 8. STORE PERFORMANCE
# =====================================================

st.header("🏪 Store Performance")

if not filtered_orders.empty:

    store_performance = (
        filtered_orders
        .groupby("store_id")["order_id"]
        .nunique()
        .reset_index(name="total_orders")
        .sort_values("total_orders", ascending=False)
    )

    top_stores = store_performance.head(10)

    fig_stores = px.bar(
        top_stores.sort_values("total_orders"),
        x="total_orders",
        y="store_id",
        orientation="h",
        text="total_orders",
        title="Top 10 Stores by Order Count",
        labels={
            "store_id": "Store ID",
            "total_orders": "Number of Orders"
        },
        template="plotly_white"
    )

    fig_stores.update_layout(
        yaxis=dict(type="category"),
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig_stores,
        use_container_width=True
    )

    st.dataframe(
        top_stores,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No store performance data is available.")

st.caption(
    "Store rankings are based on distinct order counts, not revenue."
)

st.divider()

# =====================================================
# 9. PROMOTION ANALYSIS
# =====================================================

st.header("🎯 Promotion Analysis")

if "promotion_id" in filtered_orders.columns:

    promotion_data = filtered_orders.dropna(
        subset=["promotion_id"]
    )

    if not promotion_data.empty:

        promotion_analysis = (
            promotion_data
            .groupby("promotion_id")["order_id"]
            .nunique()
            .reset_index(name="total_orders")
            .sort_values("total_orders", ascending=False)
            .head(10)
        )

        fig_promo = px.bar(
            promotion_analysis,
            x="promotion_id",
            y="total_orders",
            text="total_orders",
            title="Top Promotions by Associated Orders",
            labels={
                "promotion_id": "Promotion ID",
                "total_orders": "Number of Orders"
            },
            template="plotly_white"
        )

        st.plotly_chart(
            fig_promo,
            use_container_width=True
        )

    else:
        st.info("No promotion records are available.")

else:
    st.info("The orders dataset does not contain promotion_id.")

st.caption(
    "Associated order counts do not establish promotion effectiveness "
    "or prove that a promotion caused additional orders."
)

st.divider()

# =====================================================
# 10. AUTOMATED BUSINESS INSIGHTS
# =====================================================

st.header("💡 Business Insights")

if not filtered_orders.empty:

    insight_col1, insight_col2 = st.columns(2)

    # Highest-order month
    insight_monthly = (
        filtered_orders
        .dropna(subset=["order_date"])
        .assign(
            month=lambda df: (
                df["order_date"].dt.to_period("M").astype(str)
            )
        )
        .groupby("month")["order_id"]
        .nunique()
        .sort_values(ascending=False)
    )

    if not insight_monthly.empty:

        best_month = insight_monthly.index[0]
        best_month_orders = int(insight_monthly.iloc[0])

        insight_col1.success(
            f"📅 **Highest-order month**\n\n"
            f"{best_month} recorded {best_month_orders:,} orders "
            f"in the selected data."
        )

    # Highest-order store
    insight_stores = (
        filtered_orders
        .groupby("store_id")["order_id"]
        .nunique()
        .sort_values(ascending=False)
    )

    if not insight_stores.empty:

        best_store = insight_stores.index[0]
        best_store_orders = int(insight_stores.iloc[0])

        insight_col2.success(
            f"🏆 **Highest-order store**\n\n"
            f"Store {best_store} recorded {best_store_orders:,} "
            f"orders in the selected data."
        )

    # Average monthly order activity
    if not insight_monthly.empty:

        average_monthly_orders = insight_monthly.mean()

        st.info(
            f"📊 Average orders per represented month: "
            f"**{average_monthly_orders:,.0f}**"
        )

    st.caption(
        "These are descriptive findings for the selected data. "
        "They do not measure revenue, profit, or business causation."
    )

else:
    st.info("Select a date range and store with available orders.")

st.divider()

# =====================================================
# 11. DATASET INFORMATION
# =====================================================

with st.expander("🔍 Data Quality Summary"):

    q1, q2, q3 = st.columns(3)

    q1.metric(
        "Rows After Filtering",
        f"{len(filtered_orders):,}"
    )

    q2.metric(
        "Missing Order Dates",
        f"{filtered_orders['order_date'].isna().sum():,}"
    )

    q3.metric(
        "Missing Store IDs",
        f"{filtered_orders['store_id'].isna().sum():,}"
    )

    st.write("Preview of filtered order data:")

    st.dataframe(
        filtered_orders.head(100),
        use_container_width=True
    )

with st.expander("📂 Supporting Dataset Inventory"):

    supporting_tables = {
        "Customers": customers,
        "Stores": stores,
        "Payments": payments,
        "Returns": returns,
        "Shipments": shipments,
        "Promotions": promotions
    }

    inventory = pd.DataFrame([
        {
            "Dataset": name,
            "Rows": len(df),
            "Columns": len(df.columns)
        }
        for name, df in supporting_tables.items()
    ])

    st.dataframe(
        inventory,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# 12. FOOTER
# =====================================================

st.divider()

st.caption(
    "Synthetic Reality Lab | Python • Pandas • Plotly • Streamlit"
)