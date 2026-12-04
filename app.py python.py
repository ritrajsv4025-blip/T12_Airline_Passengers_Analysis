import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="Team T12 | Airline Analytics",
    page_icon="✈️",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("T12_Airline_Passenger_Analysis/data/flights.csv")

df = load_data()

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

df["month"] = pd.Categorical(
    df["month"],
    categories=month_order,
    ordered=True
)

# Dashboard heading
st.title("✈️ Airline Passenger Analytics Dashboard")
st.markdown("### Team T12 | Capstone Project")
st.write(
    "An interactive analysis of airline passenger traffic "
    "from 1949 to 1960."
)

st.divider()

# Sidebar filter
st.sidebar.header("Dashboard Filters")

min_year = int(df["year"].min())
max_year = int(df["year"].max())

selected_years = st.sidebar.slider(
    "Select Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

filtered_df = df[
    (df["year"] >= selected_years[0]) &
    (df["year"] <= selected_years[1])
]

# Key performance indicators
total_passengers = filtered_df["passengers"].sum()
average_passengers = filtered_df["passengers"].mean()

monthly_average = (
    filtered_df.groupby("month", observed=False)["passengers"]
    .mean()
)

busiest_month = monthly_average.idxmax()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Passengers",
    f"{total_passengers:,}"
)

col2.metric(
    "Average Passengers",
    f"{average_passengers:.1f}"
)

col3.metric(
    "Busiest Month",
    str(busiest_month)
)

col4.metric(
    "Total Records",
    len(filtered_df)
)

st.divider()

# Yearly trend
st.subheader("1. Yearly Passenger Trends")

yearly_data = (
    filtered_df.groupby("year")["passengers"].sum()
)

fig1, ax1 = plt.subplots(figsize=(11, 4))
ax1.plot(
    yearly_data.index,
    yearly_data.values,
    marker="o"
)
ax1.set_xlabel("Year")
ax1.set_ylabel("Total Passengers")
ax1.grid(True)
st.pyplot(fig1)
plt.close(fig1)

# Monthly analysis
st.subheader("2. Monthly Passenger Analysis")

monthly_data = (
    filtered_df.groupby("month", observed=False)["passengers"]
    .mean()
    .reindex(month_order)
    .dropna()
)

fig2, ax2 = plt.subplots(figsize=(11, 4))
monthly_data.plot(
    kind="bar",
    ax=ax2
)
ax2.set_xlabel("Month")
ax2.set_ylabel("Average Passengers")
ax2.tick_params(axis="x", rotation=45)
fig2.tight_layout()
st.pyplot(fig2)
plt.close(fig2)

# Heatmap
st.subheader("3. Passenger Traffic Heatmap")

pivot_data = filtered_df.pivot(
    index="month",
    columns="year",
    values="passengers"
)

pivot_data = pivot_data.reindex(month_order)

fig3, ax3 = plt.subplots(figsize=(13, 5))
sns.heatmap(
    pivot_data,
    cmap="YlOrRd",
    ax=ax3
)
ax3.set_xlabel("Year")
ax3.set_ylabel("Month")
fig3.tight_layout()
st.pyplot(fig3)
plt.close(fig3)

# Dataset table
st.subheader("4. Passenger Dataset")
st.dataframe(
    filtered_df.sort_values(["year", "month"]),
    use_container_width=True
)

# Footer
st.divider()
st.caption(
    "Team T12 | Airline Passenger Trend Analysis | "
    "B.Tech CSE AI/ML Capstone Project"
)