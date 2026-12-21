import pandas as pd
import os
from pathlib import Path
import json

# Exception Handling
try:
    df = pd.read_csv("missing_file.csv")
except FileNotFoundError:
    print("File does not exist.")
# Professional way
try:
    df = pd.read_csv('data.csv')
except Exception as e:
    print("Something went wrong:", e)

# Change directory
print(os.getcwd())
os.chdir("new_folder")

# Using pathlib (modern approach)
file_path = Path("data.csv")
df = pd.read_csv(file_path)
print(df)

# Data Validation
df = pd.read_csv("data.csv")
print(df.shape)
print(df.info())
print(df.isna().sum())
print(df.dtypes)

#  JSON Normalization
data = {
    "user": {
        "name": "Alice",
        "scores": [80, 90, 85]
    }
}
pd.json_normalize(data)

# Automating File Processing
sample_data_path = r"C:\Users\HP\PycharmProjects\PDS_MAIDS2026_Tobiloba_C7752467\new_folder\data"
dfs = []

for filename in os.listdir(sample_data_path):
    if filename.endswith(".csv"):
        file_path = os.path.join(sample_data_path, filename)
        try:
            dfs.append(pd.read_csv(file_path))
        except Exception as e:
            print(f"Error reading {filename}: {e}")

if dfs:
    combined = pd.concat(dfs, ignore_index=True)
    print(combined)
else:
    print("No CSV files found in the directory to concatenate.")
    
