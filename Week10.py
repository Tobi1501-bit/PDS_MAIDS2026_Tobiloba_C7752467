# import packages
import numpy as np
import pandas as pd
import gradio as gr
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
import warnings
warnings.filterwarnings('ignore')

#import the data
df = pd.read_csv("diabetes.csv")
print(df.head())

# X and Y variables
X = df.drop(['Outcome'], axis=1)
Y = df['Outcome']

# Splitting the data
X_train, X_test, Y_train, Y_test = train_test_split(X, Y)

# Scale the data
Scaler = StandardScaler()
X_train_scaled = Scaler.fit_transform(X_train)
X_test_scaled = Scaler.transform(X_test)

#Instiatiate Model
Model = MLPClassifier()
Model.fit(X_train_scaled,Y_train)
print("Model accuracy on training set:", Model.score(X_train_scaled, Y_train))
print("Model accuracy on test set:", Model.score(X_test_scaled, Y_test))

print(df.columns)

#Create a function for gradio
print(df.columns)
def diabetes(Pregnancies, Glucose, Blood_Pressure, SkinThickness, Insulin,BMI,Diabetes_Pedigree, Age):
            X = np.array([Pregnancies,Glucose,Blood_Pressure,SkinThickness,Insulin,BMI,Diabetes_Pedigree,Age])
            prediction = Model.predict(X.reshape(1, -1))
            return prediction

outputs = gr.Textbox()
app = gr.Interface(fn=diabetes,
inputs=['number','number','number','number','number','number','number','number'],
outputs=outputs,description="This is a diabetes model")

#To provide a shareable link
app.launch(share=True)
