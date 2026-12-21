import pandas as pd
import numpy as np
import seaborn as sns

# Load iris database
iris = sns.load_dataset("iris")

print(iris.head())
print(iris.shape)
print(iris.columns)
print(iris.dtypes)
print(iris.info())

# First rows
iris.iloc[0]

# Row 10 to 20
iris.iloc[10:20]

# Select two specific columns
print(iris[['sepal_length', 'petal_length']])

# Count records where species is 'setosa'
count = (iris['species'] == 'setosa').sum()
print(count)

# Records where sepal_length > 5
count = (iris['sepal_length'] > 5).sum()
print(count)

# Combined conditions using AND (&)
count = (
    (iris['species'] == 'setosa') &
    (iris['sepal_length'] > 5)
).sum()
print(count)

# To check if the dataset contains missing value
print(iris.isna().sum())