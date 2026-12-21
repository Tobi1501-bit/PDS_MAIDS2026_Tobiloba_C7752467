# Tutorial 3.2
#Case Study: Titanic Passenger Survival Analysis
import pandas as pd
import numpy as np
import seaborn as sns

df = sns.load_dataset("titanic")
print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)

# Find missing values
df.isna().sum()

# Fill missing age with median and missing embarked and embarked town with mode
df['age'] = df['age'].fillna(df['age'].median())
df['embarked'] = df['embarked'].fillna(df['embarked'].mode()[0])
df['embark_town'] = df['embark_town'].fillna(df['embark_town'].mode()[0])

# Drop missing deck
df = df.drop(columns=['deck'])
print(df.columns)

#Survival rate by Sex
print(df.groupby('sex')['survived'].mean())

#Survival rate by Class
df.groupby('class')['survived'].mean()

#Survival rate by Embark town
df.groupby('embark_town')['survived'].mean()

# Filtering Females in First class
Female_first_class = df[
    (df["sex"] == "female") |
    (df["class"] == "First")
]
len(Female_first_class)

# Creating new column Age Group
df['Age_Group'] = np.where(
    df['age'] < 18,
    'Child',
    'Adult'
)
print(df.columns)

# Survival rate
summary = (
    df.groupby(["pclass", "sex"])["survived"]
      .agg(passengers="count", survival_rate="mean")
      .reset_index()
)
summary["survival_rate"] = (summary["survival_rate"] * 100).round(1)
summary = summary.sort_values("survival_rate", ascending=False)
print(summary)
