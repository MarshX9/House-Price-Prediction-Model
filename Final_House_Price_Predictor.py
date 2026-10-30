import pandas as pd
import joblib
from sklearn.model_selection import train_test_split, GridSearchCV, ShuffleSplit
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error

data = pd.read_csv('Cleaned_data_bhp.csv')
#Saving the data as parameters(input) in x and the price (output) in y
x = data.drop('price', axis=1)
y = data['price']

# spliting the data keeping 80% for training and 20% for testing
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=10
)

#list of algorithms to be used to train your model
algorithms = {
    'linear_regression': { 
        'model': LinearRegression(),         # it estimates the price as linear combination of the parametrs and while training it estimates weights for each parameter
        'params': {'positive': [True, False]}
    },
    'decision_tree': {
        'model': DecisionTreeRegressor(random_state=42), # creates clusters of houses with similar parameters and assigns them average, price is predicted by following the branches of the tree according to the parameters
        'params': {
            'max_depth': [5, 10, 15, None],
            'min_samples_split': [2, 5, 10],
            'min_samples_leaf': [1, 2, 5],
            'criterion': ['squared_error'],
            'splitter': ['best', 'random']
        }
    },
    'random_forest': {
        'model': RandomForestRegressor(random_state=42, n_jobs=-1),  #creates multiple such descision trees
        'params': {
            'n_estimators': [100, 200],
            'max_depth': [10, 20, None],
            'min_samples_leaf': [1, 2, 5],
            'max_features': ['sqrt', None]
        }
    }
}

cv = ShuffleSplit(n_splits=5, test_size=0.2, random_state=0)
results, fitted = [], {}
# check the best parameters for each model
for name, config in algorithms.items():
    gs = GridSearchCV(config['model'], config['params'], cv=cv, n_jobs=-1)
    gs.fit(x_train, y_train)          
    fitted[name] = gs
    results.append({
        'model': name,
        'cv_r2': gs.best_score_,
        'test_r2': gs.score(x_test, y_test),
        'best_params': gs.best_params_
    })

print(pd.DataFrame(results))

# we use the best model to save 
best_name = max(fitted, key=lambda k: fitted[k].best_score_)
best_model = fitted[best_name].best_estimator_ 
best_model.fit(x_train,y_train) 
print("Best:", best_name)
print("Test MAE:", mean_absolute_error(y_test, best_model.predict(x_test)))

joblib.dump(best_model, "house_price_model.pkl")
joblib.dump(list(x.columns), "model_features.pkl")
