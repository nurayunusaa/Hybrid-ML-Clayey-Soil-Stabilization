from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression

def train_baseline_models(X, y):
    lr = LinearRegression().fit(X, y)
    rf = RandomForestRegressor(n_estimators=200, random_state=42).fit(X, y)
    return lr, rf
