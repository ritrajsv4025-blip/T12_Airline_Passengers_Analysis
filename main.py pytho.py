import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 55)
print("       TEAM T12 - AIRLINE PASSENGER ANALYSIS")
print("=" * 55)

# Load dataset
df = pd.read_csv(r"T12_Airline_Passenger_Analysis\data\flights.csv")

# Dataset overview
print("\n1. DATASET OVERVIEW")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("\nFirst 5 Records:")
print(df.head())

# Missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum())

# Statistical analysis
print("\n3. STATISTICAL SUMMARY")
print(df["passengers"].describe())

# Yearly passenger totals
yearly_data = df.groupby("year")["passengers"].sum()

print("\n4. YEARLY PASSENGER TOTALS")
print(yearly_data)

# Average monthly passengers
monthly_data = df.groupby("month")["passengers"].mean()

print("\n5. AVERAGE MONTHLY PASSENGERS")
print(monthly_data)

# Busiest month
busiest_month = monthly_data.idxmax()
print("\nBusiest Month:", busiest_month)

# Highest passenger record
highest_record = df.loc[df["passengers"].idxmax()]
print("\n6. HIGHEST PASSENGER RECORD")
print(highest_record)

# Create output folder
os.makedirs("T12_Airline_Passenger_Analysis/outputs", exist_ok=True)

# Graph 1: Yearly passenger trends
plt.figure(figsize=(10, 5))
plt.plot(yearly_data.index, yearly_data.values, marker="o")
plt.title("Yearly Airline Passenger Trends")
plt.xlabel("Year")
plt.ylabel("Total Passengers")
plt.grid(True)
plt.tight_layout()
plt.savefig("T12_Airline_Passenger_Analysis/outputs/yearly_trend.png")
plt.show()

# Graph 2: Monthly passenger analysis
month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

plt.figure(figsize=(11, 5))
sns.barplot(
    x=monthly_data.index,
    y=monthly_data.values,
    order=month_order
)
plt.title("Average Monthly Passenger Traffic")
plt.xlabel("Month")
plt.ylabel("Average Passengers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("T12_Airline_Passenger_Analysis/outputs/monthly_analysis.png")
plt.show()

# Graph 3: Passenger heatmap
pivot_data = df.pivot(
    index="month",
    columns="year",
    values="passengers"
)

pivot_data = pivot_data.reindex(month_order)

plt.figure(figsize=(13, 6))
sns.heatmap(pivot_data, cmap="YlOrRd")
plt.title("Airline Passenger Traffic Heatmap")
plt.xlabel("Year")
plt.ylabel("Month")
plt.tight_layout()
plt.savefig("T12_Airline_Passenger_Analysis/outputs/passenger_heatmap.png")
plt.show()

print("\n" + "=" * 55)
print("PROJECT ANALYSIS COMPLETED SUCCESSFULLY!")
print("All graphs saved inside the outputs folder.")
print("=" * 55)