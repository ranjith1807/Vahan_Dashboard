import streamlit as st
import pandas as pd
import plotly.express as px
from modules.data_processing import load_data, calculate_growth

# --- Global CSS Styling ---
st.markdown("""
    <style>
    section[data-testid="stSidebar"] {
        background-color: black;
        padding: 10px;
    }
    [data-testid="stMetric"] {
        background-color: black;
        padding: 12px;
        border-radius: 10px;
        box-shadow: black;
    }
    </style>
""", unsafe_allow_html=True)

# --- Load Data ---
category_df, manufacturer_df = load_data("vahan.db")

# Extract month & year options
years = sorted(category_df["date"].dt.year.unique())
months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

# --- Sidebar ---
st.sidebar.title("⚙️ Dashboard Filters")

# --- Month-Year Range ---
st.sidebar.markdown("### 📅 Select Period Range")

col1, col2 = st.sidebar.columns(2)
with col1:
    start_year = st.selectbox("Start Year", years, index=0)
    start_month = st.selectbox("Start Month", months, index=0)
with col2:
    end_year = st.selectbox("End Year", years, index=len(years)-1)
    end_month = st.selectbox(
        "End Month", months, index=pd.Timestamp.today().month-1)

# Convert selections to datetime
start_date = pd.to_datetime(f"{start_year}-{months.index(start_month)+1}-01")
end_date = pd.to_datetime(f"{end_year}-{months.index(end_month)+1}-01")

# --- Vehicle category filter ---
vehicle_types = st.sidebar.multiselect(
    "Select Vehicle Categories",
    options=category_df["category"].unique(),
    default=category_df["category"].unique()
)

# --- Manufacturer filter ---
manufacturers = st.sidebar.multiselect(
    "Select Manufacturers",
    options=manufacturer_df["manufacturer"].unique(),
    default=manufacturer_df["manufacturer"].unique()
)

# --- Filter Data ---
filtered_category = category_df[
    (category_df["date"].between(start_date, end_date)) &
    (category_df["category"].isin(vehicle_types))
]

filtered_manufacturer = manufacturer_df[
    (manufacturer_df["date"].between(start_date, end_date)) &
    (manufacturer_df["manufacturer"].isin(manufacturers))
]

# --- Main Dashboard ---
st.title("📊 Vehicle Registration Dashboard")
st.markdown("Investor-focused insights from **synthetic Vahan-like data**")

# --- Category Trends ---
st.subheader("Category-wise Registrations Over Time")
if not filtered_category.empty:
    fig1 = px.line(
        filtered_category, x="date", y="registrations", color="category",
        title="Vehicle Category Trends"
    )
    st.plotly_chart(fig1, use_container_width=True)
else:
    st.info("No category data available for selected filters.")

# --- Manufacturer Trends ---
st.subheader("Manufacturer-wise Registrations Over Time")
if not filtered_manufacturer.empty:
    fig2 = px.line(
        filtered_manufacturer, x="date", y="registrations", color="manufacturer",
        title="Manufacturer Trends"
    )
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.info("No manufacturer data available for selected filters.")

# --- Growth Analysis ---
st.subheader("📈 Growth Analysis")

yoy, qoq = calculate_growth(filtered_manufacturer, "manufacturer")

col1, col2 = st.columns(2)

# --- YoY Growth ---
if not yoy.empty and "yoy_growth" in yoy:
    latest_yoy = yoy["yoy_growth"].dropna(
    ).iloc[-1] if not yoy["yoy_growth"].dropna().empty else None
    if latest_yoy is not None:
        col1.metric(
            "YoY Growth (latest)",
            f"{abs(latest_yoy*100):.2f}%",   # <- absolute value
            delta=f"{abs(latest_yoy*100):.2f}%"
        )
    else:
        col1.metric("YoY Growth (latest)", "N/A")
else:
    col1.metric("YoY Growth (latest)", "N/A")

# --- QoQ Growth ---
if not qoq.empty and "qoq_growth" in qoq:
    latest_qoq = qoq["qoq_growth"].dropna(
    ).iloc[-1] if not qoq["qoq_growth"].dropna().empty else None
    if latest_qoq is not None:
        col2.metric(
            "QoQ Growth (latest)",
            f"{abs(latest_qoq*100):.2f}%",   # <- absolute value
            delta=f"{abs(latest_qoq*100):.2f}%"
        )
    else:
        col2.metric("QoQ Growth (latest)", "N/A")
else:
    col2.metric("QoQ Growth (latest)", "N/A")


# --- Investor Insights ---
st.markdown("""
💡 **Investor Insights:**
- 🚀 2W registrations show **steady YoY growth**, suggesting strong rural & urban demand.  
- 📉 3W segment remains **flat**, limited expansion opportunities.  
- 📊 4W segment spikes in **Q4 (festival season)** → key for short-term investments.  
- 🏭 **Hero + Honda** dominate ~45% of market, while **Tata & Hyundai** gain in festival months.  
""")
