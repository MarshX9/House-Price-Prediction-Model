import pandas as pd
import numpy as np
import joblib
from pathlib import Path
import matplotlib.pyplot as plt 
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import seaborn as sns
# 1. Load cleaned data
PDF_PATH = Path(
    r"D:\Downloads\CANADA DATA SET\House Price India.csv"
    )

data = pd.read_csv(PDF_PATH)

target = data['Price']

x = data.drop(['Price'], axis = 1)
y = data['Price']

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size= 0.2, random_state = 10)
train_data = x_train.join(y_train)
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
x_train, x_test, y_train, y_test = train_test_split(x,y,test_size= 0.2)
train_data = x_train.join(y_train)

x_train_s= scaler.fit_transform(x_train)
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor

def best_model(x, y):
    configs = {
        "linear": (make_pipeline(StandardScaler(), LinearRegression()), {}),
        "ridge": (make_pipeline(StandardScaler(), Ridge()),
                  {"ridge__alpha": [0.1, 1, 10, 100]}),
        "rf": (RandomForestRegressor(random_state=0),
               {"n_estimators": [100, 200], "max_depth": [None, 10, 20]}),
    }
    results = []
    for name, (est, grid) in configs.items():
        gs = GridSearchCV(est, grid, cv=5, scoring="r2", n_jobs=-1)
        gs.fit(x, y)
        results.append((name, gs.best_score_, gs.best_params_))
    return results
best_model(x,y)