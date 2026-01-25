import pandas as pd
from sklearn.ensemble import RandomForestRegressor, StackingRegressor
from sklearn.svm import SVR
from sklearn.linear_model import LinearRegression
from xgboost import XGBRegressor  # pip install xgboost if needed
from sklearn.model_selection import train_test_split
import pickle

# 1. Load your dataset
df = pd.read_csv("final_satellite_dataset.csv")

# 2. Encode categorical columns if needed
df['District'] = df['District'].astype('category').cat.codes
df['Season'] = df['Season'].astype('category').cat.codes

# 3. Features & target
X = df[['District', 'Season', 'img_ndvi', 'img_evi']]
y = df['yield']

# 4. Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Stacked ensemble model
estimators = [
    ('rf', RandomForestRegressor(n_estimators=200, random_state=42)),
    ('svr', SVR(C=100, gamma='scale')),
    ('xgb', XGBRegressor(n_estimators=300, learning_rate=0.05, random_state=42))
]

stack_model = StackingRegressor(
    estimators=estimators,
    final_estimator=LinearRegression()
)

# 6. Train the model
stack_model.fit(X_train, y_train)

# 7. Save the model to crop_model.pkl
with open("models/crop_model.pkl", "wb") as f:
    pickle.dump(stack_model, f)

print("Model saved as crop_model.pkl")
