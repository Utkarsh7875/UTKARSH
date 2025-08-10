import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("covid_data.csv")

df['Date'] = pd.to_datetime(df['Date'])

print("First 5 rows of data:")
print(df.head())
print("\nBasic Statistics:")
print(df.describe())
daily_cases = df.groupby('Date')['Cases'].sum().reset_index()
plt.figure(figsize=(10,5))
sns.lineplot(data=daily_cases, x='Date', y='Cases', marker='o', color='red')
plt.title('Daily COVID-19 Cases Trend')
plt.xlabel('Date')
plt.ylabel('Total Cases')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


region_cases = df.groupby('Region')['Cases'].sum().reset_index()

plt.figure(figsize=(8,5))
sns.barplot(data=region_cases, x='Region', y='Cases', palette='Blues_d')
plt.title('Total Cases by Region')
plt.xlabel('Region')
plt.ylabel('Total Cases')
plt.tight_layout()
plt.show()

df['Recovery Rate (%)'] = (df['Recoveries'] / df['Cases']) * 100
recovery_rate = df.groupby('Region')['Recovery Rate (%)'].mean().reset_index()
print("\nAverage Recovery Rate by Region:")
print(recovery_rate)

plt.figure(figsize=(6,4))
sns.heatmap(df[['Cases', 'Recoveries', 'Deaths']].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Between Cases, Recoveries, and Deaths')
plt.tight_layout()
plt.show()
