import pandas as pd

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df = pd.read_csv(url)

# Check
print(df.isnull().sum())
print(df.duplicated().sum())

# Cleaning
df.drop_duplicates(inplace=True)

# Feature Engineering
df['tip_percentage'] = (df['tip'] / df['total_bill']) * 100

# Save file
df.to_csv("cleaned_tips.csv", index=False)

print("Task-1 Completed ✅")