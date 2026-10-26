import pandas as pd
import joblib 
from sklearn.model_selection import train_test_split, cross_val_score
# 1. Load cleaned data

data = pd.read_csv('House_Price_Dataset_Reduced.csv')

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
reg = LinearRegression()
reg.fit(x_train_s,y_train)

LinearRegression()
x_test_s= scaler.fit_transform(x_test)

test_data = x_test.join(y_test)

#print('reg score = ', reg.score(x_test_s, y_test))

from sklearn.model_selection import ShuffleSplit
from sklearn.model_selection import cross_val_score
cv = ShuffleSplit(n_splits=5, test_size=0.2, random_state = 0)
#print(cross_val_score(LinearRegression(),x,y, cv=cv))


from sklearn.ensemble import RandomForestRegressor
forest = RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)
forest.fit(x_train_s, y_train)
#print("RF R2:", forest.score(x_test_s, y_test))
#print(cross_val_score(RandomForestRegressor(), x,y,cv=cv))

from sklearn.model_selection import GridSearchCV
from sklearn.tree import DecisionTreeRegressor

def best_model(x,y):
    algorithms = {
        'linear_regression' : {
            'model': LinearRegression(),
            'params': {
                'positive': [True, False]

            }
            
        },
        "random_forest": {
            "model": RandomForestRegressor(random_state=42, n_jobs=-1),
            "params": {
                "n_estimators": [100, 200],
                "max_depth": [10, 20, None],
                "min_samples_leaf": [1, 2, 5],
                "max_features": ["sqrt", None]
            }          

        },
       
        'decision_tree': {
            'model': DecisionTreeRegressor(random_state=42),
            'params': {
                'max_depth': [5, 10, 15, None],
                'min_samples_split': [2, 5, 10],
                'min_samples_leaf': [1, 2, 5],
                'criterion': ['squared_error', 'absolute_error'],
                'splitter': ['best', 'random']
            }
        }

     }
               
         
    scores = []
    cv = ShuffleSplit(n_splits = 10, test_size=0.2, random_state=0)
    for algorithms_name, config in algorithms.items():
        gs = GridSearchCV(config['model'], config['params'], cv=cv, return_train_score = False)
        gs.fit(x,y)
        scores.append({
            'model': algorithms_name,
            'best_score_': gs.best_score_,
            'best_params': gs.best_params_
        })
    return pd.DataFrame(scores,columns= ['model', 'best_score_','best_params'])
print(best_model(x,y))

model = DecisionTreeRegressor(best_model.best_params, random_state=42)

# Train on the full training set
best_model.fit(x_train, y_train)
 
joblib.dump(model, "house_price_decision_tree.pkl")
joblib.dump(list(x.columns), "model_features.pkl")


#Price prediction 
