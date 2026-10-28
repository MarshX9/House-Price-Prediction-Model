import os
import webbrowser
import folium
from folium.plugins import HeatMap
import joblib
import pandas as pd
import plotly.express as px

# ---------- 1. Load model and feature list ----------
model = joblib.load("house_price_model.pkl")
feature_columns = joblib.load("model_features.pkl")

# ---------- 2. Standard house (fixed); only locality varies ----------
STD = {"total_sqft": 1200, "bath": 2, "bhk": 2}

house_cols = [c for c in STD if c in feature_columns]
loc_cols = [c for c in feature_columns if c not in house_cols]
print(len(loc_cols), "locality columns; house features used:", house_cols)

rows = []
for col in loc_cols:
    row = {c: 0 for c in feature_columns}
    row.update({k: v for k, v in STD.items() if k in feature_columns})
    row[col] = 1
    rows.append(row)

X = pd.DataFrame(rows)[feature_columns]

pred = pd.DataFrame({
    "location": [c.replace("location_", "") for c in loc_cols],
    "price_lakh": model.predict(X),
})
pred["price_per_sqft"] = pred["price_lakh"] * 100000 / STD["total_sqft"]
pred = pred[pred["location"].str.lower() != "other"]  # no real place

# ---------- 3. Load coordinates ----------
coords = pd.read_csv("location_coords_cache.csv")
print("Coords columns:", coords.columns.tolist())

# Rename common alternatives to the names used below
coords = coords.rename(columns={
    "lat": "latitude",
    "lon": "longitude",
    "lng": "longitude",
    "name": "location",
    "locality": "location",
})

coords = coords.dropna(subset=["latitude", "longitude"])
coords = coords[
    coords["latitude"].between(12.7, 13.3)
    & coords["longitude"].between(77.3, 77.9)
]  # keep Bengaluru only

# ---------- 4. Merge ----------
pred["key"] = pred["location"].str.strip().str.lower()
coords["key"] = coords["location"].str.strip().str.lower()
coords = coords.drop_duplicates("key")

df_map = pred.merge(coords[["key", "latitude", "longitude"]], on="key")
print(len(pred), "predicted,", len(df_map), "matched with coordinates")
print("Unmatched examples:", list(set(pred["key"]) - set(df_map["key"]))[:10])

df_map.drop(columns="key").to_csv("map_data.csv", index=False)

# ---------- 5. Scatter plot (on a real map) ----------
fig = px.scatter_geo(
    df_map,
    lat="latitude",
    lon="longitude",
    color="price_per_sqft",
    hover_name="location",
    hover_data={"price_lakh": ":.1f", "price_per_sqft": ":.0f"},
    color_continuous_scale="YlOrRd",
    projection= "mercator",
    height=650,
    title="Predicted price per sqft by locality (1200 sqft, 2 BHK, 2 bath)",
)
fig.update_geos(
    center={"lat": 12.9716, "lon": 77.5946},
    projection_scale=30,  # Adjust zoom level here
    showland=True,
    landcolor="rgb(243, 243, 243)",
    subunitcolor="rgb(217, 217, 217)",
)
fig.write_html("price_scatter.html")
# ---------- 6. Heatmap ----------
m = folium.Map(
    location=[12.9716, 77.5946],
    zoom_start=11,
    tiles="OpenTopoMap",  # Uses a clean alternative tile layer that works locally
)
p = df_map["price_per_sqft"]
weight = (p - p.min()) / (p.max() - p.min())
HeatMap(
    list(zip(df_map["latitude"], df_map["longitude"], weight)),
    radius=25,
    blur=20,
).add_to(m)
m.save("price_heatmap.html")
# ---------- 7. Open both in the browser ----------
for f in ["price_scatter.html", "price_heatmap.html"]:
    webbrowser.open("file://" + os.path.abspath(f))
    print("DataFrame Shape:", df_map.shape)
print(df_map[["latitude", "longitude", "price_per_sqft"]].head())