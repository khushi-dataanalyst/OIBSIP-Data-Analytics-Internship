
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Retail Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ============================================================
# 2. FILE PATH AND DATA LOADING
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "cleaned_retail_sales.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    numeric_columns = [
        "Age",
        "Quantity",
        "Price per Unit",
        "Total Amount"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["Date", "Total Amount"])

    return df


try:
    df = load_data()
except FileNotFoundError:
    st.error(
        "Cleaned dataset not found. "
        "Please check data/cleaned_retail_sales.csv"
    )
    st.stop()
except Exception as error:
    st.error(f"Error loading dataset: {error}")
    st.stop()


if df.empty:
    st.error("The dataset contains no usable records.")
    st.stop()


# ============================================================
# 3. HELPER FUNCTIONS
# ============================================================

def format_inr(value):
    """Format numbers using Indian comma grouping."""

    value = round(float(value))
    sign = "-" if value < 0 else ""
    number = str(abs(value))

    if len(number) <= 3:
        return f"₹{sign}{number}"

    last_three = number[-3:]
    remaining = number[:-3]

    parts = []

    while len(remaining) > 2:
        parts.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    if remaining:
        parts.insert(0, remaining)

    return "₹" + sign + ",".join(parts + [last_three])


def create_age_groups(data):
    """Create age groups for customer analysis."""

    data = data.copy()

    data["Age Group"] = pd.cut(
        data["Age"],
        bins=[0, 20, 30, 40, 50, 60, 100],
        labels=[
            "Below 20",
            "21-30",
            "31-40",
            "41-50",
            "51-60",
            "Above 60"
        ],
        include_lowest=True
    )

    return data


# ============================================================
# 4. DASHBOARD HEADER
# ============================================================

st.title("📊 Retail Sales Analytics Dashboard")

st.markdown(
    """
    Explore retail sales performance, customer demographics,
    product categories and business insights through interactive
    visualisations.
    """
)

st.divider()


# ============================================================
# 5. SIDEBAR FILTERS
# ============================================================

st.sidebar.title("🔎 Dashboard Filters")

st.sidebar.markdown("Use the filters to explore the dataset.")

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

gender_options = sorted(df["Gender"].dropna().unique().tolist())

selected_genders = st.sidebar.multiselect(
    "Select Gender",
    options=gender_options,
    default=gender_options
)

category_options = sorted(
    df["Product Category"].dropna().unique().tolist()
)

selected_categories = st.sidebar.multiselect(
    "Select Product Category",
    options=category_options,
    default=category_options
)

min_age = int(df["Age"].min())
max_age = int(df["Age"].max())

selected_age = st.sidebar.slider(
    "Select Customer Age Range",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)


# ============================================================
# 6. APPLY FILTERS
# ============================================================

filtered_df = df.copy()

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        (filtered_df["Date"].dt.date >= start_date) &
        (filtered_df["Date"].dt.date <= end_date)
    ]

elif isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 1:
    selected_date = selected_dates[0]

    filtered_df = filtered_df[
        filtered_df["Date"].dt.date == selected_date
    ]

if selected_genders:
    filtered_df = filtered_df[
        filtered_df["Gender"].isin(selected_genders)
    ]
else:
    filtered_df = filtered_df.iloc[0:0]

if selected_categories:
    filtered_df = filtered_df[
        filtered_df["Product Category"].isin(selected_categories)
    ]
else:
    filtered_df = filtered_df.iloc[0:0]

filtered_df = filtered_df[
    filtered_df["Age"].between(
        selected_age[0],
        selected_age[1]
    )
]


# ============================================================
# 7. KPI METRICS
# ============================================================

st.header("📌 Sales Performance Overview")

if filtered_df.empty:
    st.warning(
        "No records match your selected filters. "
        "Please change the filters."
    )
    st.stop()

total_revenue = filtered_df["Total Amount"].sum()
total_transactions = filtered_df["Transaction ID"].nunique()
average_order_value = (
    total_revenue / total_transactions
    if total_transactions else 0
)
total_quantity = filtered_df["Quantity"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    format_inr(total_revenue)
)

col2.metric(
    "Total Transactions",
    f"{total_transactions:,}"
)

col3.metric(
    "Average Transaction Value",
    format_inr(average_order_value)
)

col4.metric(
    "Total Quantity Sold",
    f"{total_quantity:,}"
)

st.divider()


# ============================================================
# 8. MONTHLY SALES TREND
# ============================================================

st.header("📈 Monthly Sales Analysis")

monthly_sales = (
    filtered_df
    .set_index("Date")
    .resample("MS")["Total Amount"]
    .sum()
    .reset_index()
)

monthly_sales["Month"] = monthly_sales["Date"].dt.strftime("%b %Y")

fig_monthly = px.line(
    monthly_sales,
    x="Month",
    y="Total Amount",
    markers=True,
    title="Monthly Revenue Trend",
    labels={
        "Month": "Month",
        "Total Amount": "Revenue (₹)"
    }
)

fig_monthly.update_layout(
    template="plotly_white",
    xaxis_title="Month",
    yaxis_title="Revenue (₹)"
)

st.plotly_chart(fig_monthly, use_container_width=True)

st.caption(
    "Note: January 2024 contains only one day of data "
    "(1 January 2024), so it is an incomplete month."
)


# ============================================================
# 9. QUARTERLY SALES ANALYSIS
# ============================================================

st.subheader("Quarterly Revenue")

quarterly_sales = filtered_df.copy()

quarterly_sales["Quarter"] = (
    quarterly_sales["Date"].dt.to_period("Q").astype(str)
)

quarterly_sales = (
    quarterly_sales
    .groupby("Quarter")["Total Amount"]
    .sum()
    .reset_index()
)

fig_quarterly = px.bar(
    quarterly_sales,
    x="Quarter",
    y="Total Amount",
    text_auto=".2s",
    title="Quarterly Revenue Comparison",
    labels={
        "Quarter": "Quarter",
        "Total Amount": "Revenue (₹)"
    }
)

fig_quarterly.update_layout(template="plotly_white")

st.plotly_chart(fig_quarterly, use_container_width=True)

st.caption(
    "Note: Q1 2024 is incomplete because the dataset contains "
    "only 1 January 2024 for that quarter."
)

st.divider()


# ============================================================
# 10. PRODUCT CATEGORY ANALYSIS
# ============================================================

st.header("🛍️ Product Category Analysis")

category_sales = (
    filtered_df
    .groupby("Product Category")
    .agg(
        Revenue=("Total Amount", "sum"),
        Quantity_Sold=("Quantity", "sum"),
        Transactions=("Transaction ID", "nunique")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    fig_category = px.bar(
        category_sales.sort_values("Revenue", ascending=False),
        x="Product Category",
        y="Revenue",
        color="Product Category",
        text_auto=".2s",
        title="Revenue by Product Category"
    )

    fig_category.update_layout(template="plotly_white")

    st.plotly_chart(fig_category, use_container_width=True)

with col2:
    fig_pie = px.pie(
        category_sales,
        names="Product Category",
        values="Revenue",
        hole=0.45,
        title="Revenue Contribution by Category"
    )

    st.plotly_chart(fig_pie, use_container_width=True)

st.subheader("Category Performance Table")

category_display = category_sales.copy()

category_display["Revenue"] = category_display["Revenue"].apply(format_inr)

st.dataframe(
    category_display,
    use_container_width=True,
    hide_index=True
)

st.divider()


# ============================================================
# 11. GENDER ANALYSIS
# ============================================================

st.header("👥 Gender Analysis")

gender_sales = (
    filtered_df
    .groupby("Gender")
    .agg(
        Revenue=("Total Amount", "sum"),
        Transactions=("Transaction ID", "nunique")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    fig_gender = px.bar(
        gender_sales,
        x="Gender",
        y="Revenue",
        color="Gender",
        text_auto=".2s",
        title="Revenue by Gender"
    )

    st.plotly_chart(fig_gender, use_container_width=True)

with col2:
    fig_gender_pie = px.pie(
        gender_sales,
        names="Gender",
        values="Transactions",
        hole=0.45,
        title="Transactions by Gender"
    )

    st.plotly_chart(fig_gender_pie, use_container_width=True)

st.divider()


# ============================================================
# 12. CUSTOMER AGE ANALYSIS
# ============================================================

st.header("🎂 Customer Age Analysis")

age_df = create_age_groups(filtered_df)

age_sales = (
    age_df
    .groupby("Age Group", observed=False)
    .agg(
        Revenue=("Total Amount", "sum"),
        Transactions=("Transaction ID", "nunique")
    )
    .reset_index()
)

age_sales = age_sales[age_sales["Transactions"] > 0]

fig_age = px.bar(
    age_sales,
    x="Age Group",
    y="Revenue",
    color="Age Group",
    text_auto=".2s",
    title="Revenue by Customer Age Group"
)

st.plotly_chart(fig_age, use_container_width=True)

fig_age_distribution = px.histogram(
    filtered_df,
    x="Age",
    nbins=15,
    title="Customer Age Distribution"
)

st.plotly_chart(
    fig_age_distribution,
    use_container_width=True
)

st.divider()


# ============================================================
# 13. TRANSACTION DISTRIBUTION
# ============================================================

st.header("📦 Transaction Analysis")

fig_box = px.box(
    filtered_df,
    x="Product Category",
    y="Total Amount",
    color="Product Category",
    title="Transaction Amount Distribution by Category"
)

st.plotly_chart(fig_box, use_container_width=True)

st.divider()


# ============================================================
# 14. CORRELATION ANALYSIS
# ============================================================

st.header("🔗 Correlation Analysis")

correlation_columns = [
    "Age",
    "Quantity",
    "Price per Unit",
    "Total Amount"
]

correlation_matrix = filtered_df[
    correlation_columns
].corr()

fig_corr = px.imshow(
    correlation_matrix,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="RdBu_r",
    title="Correlation Heatmap"
)

st.plotly_chart(fig_corr, use_container_width=True)

st.caption(
    "Correlation measures association between numerical variables. "
    "It does not prove cause and effect."
)

st.divider()


# ============================================================
# 15. KEY BUSINESS INSIGHTS
# ============================================================

st.header("💡 Key Business Insights")

st.markdown(
    "Important findings automatically calculated from the "
    "currently selected data."
)

best_category = category_sales.loc[
    category_sales["Revenue"].idxmax()
]

best_gender = gender_sales.loc[
    gender_sales["Revenue"].idxmax()
]

best_age = age_sales.loc[
    age_sales["Revenue"].idxmax()
]

best_month = monthly_sales.loc[
    monthly_sales["Total Amount"].idxmax()
]

insight_col1, insight_col2 = st.columns(2)

with insight_col1:
    st.subheader("🏆 Highest Revenue Category")

    st.metric(
        "Top Category",
        best_category["Product Category"],
        format_inr(best_category["Revenue"])
    )

    st.write(
        f"{best_category['Product Category']} generated the "
        f"highest revenue among the selected categories."
    )

    st.subheader("👥 Highest Revenue Gender")

    st.metric(
        "Top Gender",
        best_gender["Gender"],
        format_inr(best_gender["Revenue"])
    )

    st.write(
        f"{best_gender['Gender']} customers contributed the "
        "highest revenue in the selected data."
    )

with insight_col2:
    st.subheader("🎂 Highest Revenue Age Group")

    st.metric(
        "Top Age Group",
        str(best_age["Age Group"]),
        format_inr(best_age["Revenue"])
    )

    st.write(
        f"Customers aged {best_age['Age Group']} generated "
        "the highest revenue among the selected age groups."
    )

    st.subheader("📅 Highest Revenue Month")

    st.metric(
        "Best Month",
        best_month["Month"],
        format_inr(best_month["Total Amount"])
    )

    st.write(
        f"{best_month['Month']} recorded the highest revenue "
        "among the months in the selected data."
    )


st.subheader("📊 Additional Findings")

st.write(
    f"- Total revenue from the selected records: "
    f"**{format_inr(total_revenue)}**."
)

st.write(
    f"- Total transactions analysed: **{total_transactions:,}**."
)

st.write(
    f"- Average transaction value: "
    f"**{format_inr(average_order_value)}**."
)

st.write(
    f"- Total quantity sold: **{total_quantity:,} units**."
)

st.divider()


# ============================================================
# 16. BUSINESS RECOMMENDATIONS
# ============================================================

st.header("🚀 Business Recommendations")

st.markdown(
    """
    Based on the sales and customer analysis, the following
    actions could help improve retail business performance.
    """
)

recommendations = [
    (
        "1. Focus on High-Revenue Categories",
        "Prioritise inventory planning and suitable promotions "
        "for categories generating the highest revenue. "
        "Continue monitoring category performance."
    ),
    (
        "2. Improve Customer Engagement",
        "Use customer demographic findings to develop relevant "
        "marketing campaigns. Test different offers and compare "
        "their results before expanding them."
    ),
    (
        "3. Plan Seasonal Promotions",
        "Use monthly and quarterly sales trends to identify "
        "strong and weak sales periods. Plan promotional "
        "campaigns and inventory accordingly."
    ),
    (
        "4. Increase Average Transaction Value",
        "Test product bundles, cross-selling and relevant "
        "complementary product offers to encourage customers "
        "to purchase more items per transaction."
    ),
    (
        "5. Monitor Sales Performance Regularly",
        "Track revenue, transaction count, average transaction "
        "value and category performance every month to identify "
        "changes early."
    )
]

for title, description in recommendations:
    with st.expander(title, expanded=True):
        st.write(description)


st.info(
    "These are suggested business actions based on the available "
    "dataset. Their actual impact should be tested using future "
    "sales data."
)

st.divider()


# ============================================================
# 17. DETAILED SALES RECORDS
# ============================================================

st.header("📋 Detailed Sales Records")

st.write(
    f"Showing {len(filtered_df):,} records after applying filters."
)

st.dataframe(
    filtered_df.sort_values("Date", ascending=False),
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data as CSV",
    data=csv_data,
    file_name="filtered_retail_sales.csv",
    mime="text/csv"
)


# ============================================================
# 18. FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;">
        <p><b>Retail Sales Analytics Dashboard</b></p>
        <p>Oasis Infobyte Data Analytics Internship | Task 1</p>
        <p>Developed using Python, Pandas, Streamlit and Plotly</p>
    </div>
    """,
    unsafe_allow_html=True
)
