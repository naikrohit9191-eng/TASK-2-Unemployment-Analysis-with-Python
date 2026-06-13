# Unemployment Analysis with Python

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Unemployment.csv")

# Display first rows
print("First 5 Records:")
print(df.head())

# Data Information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# ---------------------------
# Visualization 1: Trend Over Time
# ---------------------------
plt.figure(figsize=(12,6))
sns.lineplot(x='Date',
             y='Estimated Unemployment Rate (%)',
             data=df,
             marker='o')

plt.title("Unemployment Rate Trend in India")
plt.xlabel("Year")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.show()

# ---------------------------
# Covid Impact Analysis
# ---------------------------
covid_period = df[df['Date'] >= '2020-03-01']

plt.figure(figsize=(12,6))
sns.lineplot(x='Date',
             y='Estimated Unemployment Rate (%)',
             data=covid_period,
             color='red',
             marker='o')

plt.title("Impact of COVID-19 on Unemployment")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.show()

# ---------------------------
# Monthly Pattern Analysis
# ---------------------------
df['Month'] = df['Date'].dt.month_name()

monthly_avg = df.groupby('Month')[
    'Estimated Unemployment Rate (%)'
].mean()

# Reorder months
month_order = ['January','February','March','April','May','June',
               'July','August','September','October','November','December']

monthly_avg = monthly_avg.reindex(month_order)

plt.figure(figsize=(12,6))
sns.barplot(x=monthly_avg.index,
            y=monthly_avg.values)

plt.xticks(rotation=45)
plt.title("Average Monthly Unemployment Rate")
plt.ylabel("Rate (%)")
plt.xlabel("Month")
plt.show()

# ---------------------------
# Yearly Average Unemployment
# ---------------------------
df['Year'] = df['Date'].dt.year

yearly_avg = df.groupby('Year')[
    'Estimated Unemployment Rate (%)'
].mean()

print("\nYearly Average Unemployment Rate:")
print(yearly_avg)

plt.figure(figsize=(8,5))
yearly_avg.plot(kind='bar')
plt.title("Year-wise Average Unemployment Rate")
plt.ylabel("Rate (%)")
plt.show()
