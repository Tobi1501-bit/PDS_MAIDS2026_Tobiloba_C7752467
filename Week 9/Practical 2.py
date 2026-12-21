
import pandas as pd
import numpy as np
from sklearn import model_selection
from sklearn.linear_model import LogisticRegression
import pickle

# Load dataset
df = pd.read_csv('AirQualityUCI.csv')

# Remove empty columns
df = df.dropna(axis=1, how='all')

# Drop rows with missing values
df = df.dropna()

df = df.replace(-200, np.nan)


# Split data
array = df.values
X = array[:,[3, 6, 8, 10, 11, 12, 13, 14]]
Y = array[:,2]
test_size = 0.2
seed = 42
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y,test_size=test_size, random_state=seed)
# Fit the model on training set
model = LogisticRegression(solver='lbfgs', max_iter=1000)
model.fit(X_train, Y_train)

# save the model to disk
filename = 'finalized_model'
pickle.dump(model, open(filename, 'wb'))

loaded_model = pickle.load(open(filename, 'rb'))
result = loaded_model.score(X_test, Y_test)
print(result)
