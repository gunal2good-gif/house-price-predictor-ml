import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression

data = pd.read_csv("dataset.csv")

X = data[["area", "bedrooms", "bathrooms", "age"]]
y = data["price"]

model = LinearRegression()
model.fit(X, y)

with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model trained and saved as model.pkl")