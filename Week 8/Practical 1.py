# Part 1; Linear Regression
# Importing Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from xlsxwriter import color

# Read csv
df = pd.read_csv('weight-height.csv')
print(df.head())

# Checking for null values
df.isnull().sum()
print(df.shape)

# Plot Gender vs Weight
x1 = df.iloc[:,0].values
y1 = df.iloc[:,2].values
plt.scatter(x1, y1, label = 'Gender', color = 'Green', s = 50)
plt.xlabel('Gender')
plt.ylabel('Weight')
plt.title('Gender vs Weight')
plt.legend()
plt.show()

# Height vs Weight
x1 = df.iloc[:,1].values
y1 = df.iloc[:,2].values
plt.scatter(x1, y1, label = 'Height', color = 'Orange', s = 50)
plt.xlabel('Height')
plt.ylabel('Weight')
plt.title('Height vs Weight')
plt.legend(loc = 'lower right')
plt.show()

#Seperatng dependent and independent variable
#X-Independent variable
X = df.iloc[:, 1:2].values
print(X)

#y-dependent or target variable
y = df.iloc[:, 2].values
print(y)

#Splitting the dataset into training and testing set
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=123)

#Creating linear regression model
from sklearn.linear_model import LinearRegression
regressor = LinearRegression()
regressor.fit(X_train, y_train)

#predicting the test set
y_pred = regressor.predict(X_test)

# Predicting the Test set results
y_pred = regressor.predict(X_test)
print('Coefficients: ', regressor.coef_)
# The mean squared error
print("Mean squared error: %.2f" % np.mean((regressor.predict(X_test) -
y_test) ** 2))
# Explained variance score: 1 is perfect prediction
print('Variance score: %.2f' % regressor.score(X_test, y_test))
