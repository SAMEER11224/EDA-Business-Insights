import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Dashboard Color Palette
GOLD = "#D4AF37"
CHAMPAGNE = "#E8D5A3"
BRONZE = "#80652D"
BLACK = "#101010"
CHARCOAL = "#1C1C1C"

# Reusable Chart Styling Function
def style_chart(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#F5F5F5",
            size=12
        ),
        title_font=dict(
            color=CHAMPAGNE,
            size=18
        ),
        legend_title_text="",
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    fig.update_xaxes(
        title_text="",
        gridcolor="rgba(255,255,255,0.06)"
    )

    fig.update_yaxes(
        title_text="",
        gridcolor="rgba(255,255,255,0.06)"
    )

    return fig

# Page Configuration
st.set_page_config(
    page_title="Superstore Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom CSS
with open("style.css", encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# Dashboard Header
st.markdown("""
    <div class="dashboard-header">
        <div class="header-label">BUSINESS INTELLIGENCE</div>
        <h1>Superstore Analytics</h1>
        <p>Sales Performance • Profitability • Business Insights</p>
    </div>
""", unsafe_allow_html=True)

# Load Dataset
@st.cache_data
def load_data():
    df = pd.read_csv("Dataset/superstore.csv", encoding="latin1")
    return df

df = load_data()

# Sidebar
st.sidebar.title("Dashboard Filters")
st.sidebar.write("Customize your analysis")

# Date Conversion
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")

df["Year"] = df["Order Date"].dt.year

# Dashboard Filters
selected_year = st.sidebar.multiselect(
    "Select Year",
    options=sorted(df["Year"].unique()),
    default=sorted(df["Year"].unique())
)

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_category = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

# Apply Filters
filtered_df = df[
    (df["Year"].isin(selected_year)) &
    (df["Region"].isin(selected_region)) &
    (df["Category"].isin(selected_category))
]

# KPI Calculations
total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df["Profit"].sum()

total_orders = filtered_df["Order ID"].nunique()

total_customers = filtered_df["Customer ID"].nunique()

profit_margin = (total_profit / total_sales) * 100 if total_sales != 0 else 0

average_order_value = total_sales / total_orders if total_orders != 0 else 0

# KPI Cards
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"{total_sales:,.2f}")

col2.metric("Total Profit", f"{total_profit:,.2f}")

col3.metric("Total Orders", f"{total_orders:,}")

col4, col5, col6 = st.columns(3)

col4.metric("Total Customers", f"{total_customers:,}")

col5.metric("Profit Margin", f"{profit_margin:.2f}%")

col6.metric("Average Order Value", f"{average_order_value:,.2f}")

# Monthly Sales and Profit Analysis
monthly_analysis = filtered_df.groupby(
    pd.Grouper(key="Order Date", freq="MS")
)[["Sales", "Profit"]].sum().reset_index()

# Monthly Sales and Profit Chart
fig_monthly = px.line(
    monthly_analysis,
    x="Order Date",
    y=["Sales", "Profit"],
    title="Monthly Sales & Profit Trend",
    markers=True,
    color_discrete_sequence=[GOLD, CHAMPAGNE]
)

st.plotly_chart(style_chart(fig_monthly))

# Category-wise Sales and Profit Analysis
category_analysis = filtered_df.groupby("Category")[
    ["Sales", "Profit"]
].sum().reset_index()

# Category-wise Sales and Profit Chart
fig_category = px.bar(
    category_analysis,
    x="Category",
    y=["Sales", "Profit"],
    title="Category-wise Sales & Profit",
    barmode="group",
    color_discrete_sequence=[GOLD, CHAMPAGNE]
)

fig_category.update_traces(
    width=0.25,
    offset=-0.27,
    selector=dict(name="Sales")
)

fig_category.update_traces(
    width=0.25,
    offset=0.02,
    selector=dict(name="Profit")
)

fig_category.update_layout(
    height=500
)

# Region-wise Sales and Profit Analysis
region_analysis = filtered_df.groupby("Region")[
    ["Sales", "Profit"]
].sum().reset_index()

region_analysis = region_analysis.sort_values(
    by="Sales",
    ascending=True
)

# Region-wise Sales and Profit Chart
fig_region = px.bar(
    region_analysis,
    x=["Sales", "Profit"],
    y="Region",
    title="Region-wise Sales & Profit",
    orientation="h",
    barmode="group",
    color_discrete_sequence=[GOLD, CHAMPAGNE]
)

# Customize Bar Thickness and Spacing
fig_region.update_traces(
    width=0.30,
    offset=-0.31,
    selector=dict(name="Sales")
)

fig_region.update_traces(
    width=0.30,
    offset=0.01,
    selector=dict(name="Profit")
)

fig_region.update_layout(
    height=500
)

# Category and Region Chart Layout
chart_col1, chart_col2 = st.columns(2)

chart_col1.plotly_chart(style_chart(fig_category))

chart_col2.plotly_chart(style_chart(fig_region))

# Category-wise Sales Distribution
sales_distribution = filtered_df.groupby(
    "Category"
)["Sales"].sum().reset_index()

# Sales Distribution Donut Chart
fig_donut = px.pie(
    sales_distribution,
    names="Category",
    values="Sales",
    title="Sales Distribution by Category",
    hole=0.55,
    color="Category",
    color_discrete_map={
        "Technology": GOLD,
        "Furniture": CHAMPAGNE,
        "Office Supplies": BRONZE
    }
)

fig_donut.update_layout(height=450)

# Top 10 Products by Sales
top_products = filtered_df.groupby(
    "Product Name"
)["Sales"].sum().nlargest(10).reset_index()

top_products = top_products.sort_values(
    by="Sales",
    ascending=True
)

# Top 10 Products Chart
fig_products = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Products by Sales",
    color_discrete_sequence=[GOLD]
)

fig_products.update_traces(width=0.40)

fig_products.update_layout(height=450)

# Donut and Top Products Chart Layout
chart_col3, chart_col4 = st.columns(2)

chart_col3.plotly_chart(style_chart(fig_donut))

chart_col4.plotly_chart(style_chart(fig_products))

# Dynamic Business Insights
if not filtered_df.empty:

    best_category = filtered_df.groupby(
        "Category"
    )["Sales"].sum().idxmax()

    best_region = filtered_df.groupby(
        "Region"
    )["Profit"].sum().idxmax()

    lowest_profit_category = filtered_df.groupby(
        "Category"
    )["Profit"].sum().idxmin()

    best_product = filtered_df.groupby(
        "Product Name"
    )["Sales"].sum().idxmax()

    st.subheader("Key Business Insights")

    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:
        st.markdown(f"""
            <div class="insight-card">
                <h4>Highest Sales Category</h4>
                <h2>{best_category}</h2>
                <p>Category generating the highest revenue.</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            <div class="insight-card">
                <h4>Lowest Profit Category</h4>
                <h2>{lowest_profit_category}</h2>
                <p>Category generating the lowest total profit.</p>
            </div>
        """, unsafe_allow_html=True)

    with insight_col2:
        st.markdown(f"""
            <div class="insight-card">
                <h4>Most Profitable Region</h4>
                <h2>{best_region}</h2>
                <p>Region generating the highest profit.</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            <div class="insight-card">
                <h4>Top Product by Revenue</h4>
                <h2>{best_product}</h2>
                <p>Product generating the highest sales revenue.</p>
            </div>
        """, unsafe_allow_html=True)

else:
    st.info("No data available for the selected filters.")


# Dashboard Footer
st.markdown("""
    <div class="dashboard-footer">
        <h4>Superstore Business Analytics</h4>
        <p>Exploratory Data Analysis & Business Intelligence Project</p>
        <p>Built with Python, Pandas, Plotly & Streamlit</p>
    </div>
""", unsafe_allow_html=True)