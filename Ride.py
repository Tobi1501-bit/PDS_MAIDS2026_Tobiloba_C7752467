import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#%%
# Loading the dataset
df = pd.read_csv('TaxiRideShare.csv', low_memory=False) # Because prices values are mixed of numbers and letters

# Save as a new CSV file
df.to_csv("Taxi_Cleaned.csv", index=False)

# Read the copied file
df_copy = pd.read_csv("Taxi_Cleaned.csv", low_memory=False)

print(df_copy.head())
print(df_copy.shape)
print(df_copy.info())

# Convert ? in prices
df_copy["price"] = pd.to_numeric(df_copy["price"], errors="coerce")
# Replace empty strings with NaN
df_copy.replace("?", np.nan, inplace=True)
# Convert Into a Correct date format
df_copy['datetime'] = pd.to_datetime(df_copy['datetime'], format="%d/%m/%Y %H:%M")
#print(df.to_string())

#print(df_copy["price"].iloc[14:20])

# Identify categorical columns
categorical_columns = df_copy.select_dtypes(
    include=["object", "str", "category"]
).columns

# Fill missing values
for col in categorical_columns:
    df_copy[col] = df_copy[col].fillna("Unknown")

# Fill missing numerical values with median
# Identify numerical columns
numerical_columns = df_copy.select_dtypes(include=np.number).columns

# Fill missing values with the median
for column in numerical_columns:
    df_copy[column] = df_copy[column].fillna(df_copy[column].median())

#duplicates = df.duplicated().sum()
#print("Total duplicate rows:", duplicates)
#print(df_co
# py["source"].iloc[14:25])

# 7. Drop unnecessary columns
df_copy.drop(
    columns=["timestamp", "datetime", "visibility.1"],
    errors="ignore"
)

print(df_copy.isnull().sum())
print("Duplicates:", df_copy.duplicated().sum())
print(df_copy.dtypes)

df_copy.to_csv("TaxiRideShare_Cleaned.csv", index=False)

print("\nDataset cleaned and saved successfully!")