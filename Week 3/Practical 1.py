#import ssl
import ssl

# Bypass corporate/school network SSL certificate errors
ssl._create_default_https_context = ssl._create_unverified_context

#import seaborn, pandas and numpy

import seaborn as sns
import pandas as pd
import numpy as np

#load tips dataset
df = sns.load_dataset("tips")

print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())
print(df.tail())

df[['total_bill', 'tip', 'day', 'time']].head()
df.iloc[0]
df.iloc[10:20]
df.loc[0:5, ['total_bill', 'tip']]
df.loc[20:30, ['total_bill', 'size']]

# filtering
df[df['day'] == 'Sun']
df[(df['day'] == 'Sun') & (df['total_bill'] > 20)]

# total bill > 25
print(df[df['total_bill'] > 25])
count = df[df['total_bill'] > 25].count()
print(count)

#Query
df.query("day == 'Sun' and total_bill > 20")

#Duplicate
count = df.duplicated().sum()
print(count)

#summary & Grouping
print(df.describe())
print(df.groupby('day')['tip'].mean())

# DaY with highest tip
Highest_tip_day = (df.groupby('day')['tip'].mean().idxmax())
print("Day with the highest average tip:", Highest_tip_day)
#highest_value = average_tips.max()

# Time with highest average total bill
highest_average_total_bill = df.groupby('time')['total_bill'].mean().idxmax()
print("ime with highest average total bill:", highest_average_total_bill)




