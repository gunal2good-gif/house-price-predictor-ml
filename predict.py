import pickle

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

area = float(input("Enter area in sq.ft: "))
bedrooms = int(input("Enter number of bedrooms: "))
bathrooms = int(input("Enter number of bathrooms: "))
age = int(input("Enter house age: "))

prediction = model.predict([[area, bedrooms, bathrooms, age]])

print(f"Estimated House Price: ₹{prediction[0]:,.2f}")