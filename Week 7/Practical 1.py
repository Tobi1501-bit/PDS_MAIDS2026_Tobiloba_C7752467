import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")

# Using List
product_data=[['e-book', 2000], ['plants', 6000], ['Pencil', 3000]]

# 2d list, similar to 2d array
indexes=[1,2,3]
columns_name=['product', 'unit_sold']
product_df = pd.DataFrame(data=product_data, index=indexes, columns=columns_name)
print(product_df)


# using dictionaries
product_data={'product': ['e-book', 'plants', 'Pencil'], 'unit_sold':
[2000, 5000, 3000]}
product_df = pd.DataFrame(data=product_data)
print(product_df)


# using numpy array
products = np.array([['','product','unit_sold'], [1, 'E-book',2000],
[2, 'Plants', 6000], [3, 'Pencil', 3000]])
product_pf = pd.DataFrame(data=products[1:,1:],index=products[1:,0 ],
columns=products[0,1:])
print(product_pf) # output is same as of first case

df = pd.read_csv('dirtydata (2).csv')
print(df.head(10))
print(df.info())
print(df.isna().sum())
print(df.duplicated())

#Remove Rows
df = pd.read_csv('dirtydata (2).csv')
new_df = df.dropna()
print(new_df.to_string())

#Replace Empty Values
df = pd.read_csv('dirtydata (2).csv')
df.fillna(130)
print(df.to_string())

#Replace Only For Specified Columns
df = pd.read_csv('dirtydata (2).csv')
df["Calories"].fillna(130)

#Replace Using Mean, Median, or Mode
df = pd.read_csv('dirtydata (2).csv')
x = df["Calories"].mean()
df["Calories"].fillna(x)

# Median
df = pd.read_csv('dirtydata (2).csv')
x = df["Calories"].median()
df["Calories"].fillna(x)

# Mode
df = pd.read_csv('dirtydata (2).csv')
x = df["Calories"].mode()[0]
df["Calories"].fillna(x)

# Convert Into a Correct Format
df = pd.read_csv('dirtydata (2).csv')
df['Date'] = pd.to_datetime(df['Date'], format='mixed')

#Removing Rows
df.dropna(subset=['Date'], inplace = True)

#Replacing Values
df.loc[7, 'Duration'] = 45

#Removing Rows
for x in df.index:
   if df.loc[x, "Duration"] > 120:
    df.drop(x, inplace = True)

#Discovering Duplicates
print(df.duplicated())

#Removing Duplicates
df.drop_duplicates(inplace = True)
