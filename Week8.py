# Part 1; Linear Regression
# Imporing Libraries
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


#Part 2; Case Study
# Create  dataset
data = {
"Hours_Studied": [1,2,3,4,5,6,7,8,9,10],
"Exam_Score": [40,42,50,55,60,65,70,75,85,90]
}
df = pd.DataFrame(data)
print(df)

# Visualise the Data
plt.scatter(df['Hours_Studied'], df['Exam_Score'])
plt.xlabel('Hours_Studied')
plt.ylabel('Exam_Score')
plt.title('Hours_Studied vs Exam_Score')
plt.show()

# Prepare Training Data
X = df[["Hours_Studied"]]
y = df["Exam_Score"]

#Split the Dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# make prwdiction
predictions = model.predict(X_test)
print(predictions)

#Evaluate the model
from sklearn.metrics import mean_squared_error, r2_score
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)
print("Mean Squared Error:", mse)
print("R² Score:", r2)

#visualize the regression
plt.scatter(X, y)
plt.plot(X, model.predict(X), color="red")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.show()

#Make prediction
model.predict([[7.5]])

