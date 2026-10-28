import pandas as pd
import joblib

model = joblib.load("house_price_model.pkl")
feature_columns = joblib.load("model_features.pkl")

numeric_cols = ["size", "total_sqft", "balcony", "bath"]   
localities = [c for c in feature_columns if c not in numeric_cols]
lookup = {name.lower(): name for name in localities}   


while True:
    typed = input("Enter location: ").strip()
    if typed.lower() in lookup:
        location = lookup[typed.lower()]
        break
    print("Location not found. Please try again.")

bhk = int(input("Enter BHK: "))
sqft = float(input("Total square footage: "))
balcony = int(input("Number of balconies: "))
bath = int(input("Number of bathroom: "))
new_property = {col: 0 for col in feature_columns}   
new_property["size"] = bhk
new_property["total_sqft"] = sqft
new_property["balcony"] = balcony
new_property["bath"] = bath
new_property[location] = 1                           

input_data = pd.DataFrame([new_property])[feature_columns]
print(f"Estimated price: {model.predict(input_data)[0]:,.2f} Lakh Rupees")
