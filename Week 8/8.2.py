#Part 2; Case Study
# Part 1; Linear Regression
# Imporing Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import os
from xlsxwriter import color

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

