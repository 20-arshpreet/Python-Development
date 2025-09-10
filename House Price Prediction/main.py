import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, r2_score

# Loading training and test datasets:
train_data = pd.read_csv("house_prediction/train.csv")
test_data = pd.read_csv("house_prediction/test.csv")

print("Train shape:", train_data.shape)
print("Test shape:", test_data.shape)

# Selecting features:
features = ["GrLivArea", "BedroomAbvGr", "FullBath", "LotArea", "Neighborhood"]
target = "SalePrice"

X_train = train_data[features]
y_train = train_data[target]

X_test = test_data[features]

# Handling missing values:
X_train = X_train.fillna(X_train.median(numeric_only=True))
X_test = X_test.fillna(X_test.median(numeric_only=True))

# Preprocessing:
numeric_features = ["GrLivArea", "BedroomAbvGr", "FullBath", "LotArea"]
categorical_features = ["Neighborhood"]

numeric_transformer = "passthrough"
categorical_transformer = OneHotEncoder(handle_unknown="ignore")

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features),
    ]
)

# Building pipeline:
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression())
])

# Training model:
model.fit(X_train, y_train)

# Predicting house prices for test set:
test_predictions = model.predict(X_test)

# Saving predictions:
submission = pd.DataFrame({
    "Id": test_data["Id"],
    "SalePrice": test_predictions
})
submission.to_csv("submission.csv", index=False)

print("\nPredictions saved to submission.csv")

# Evaluating training data performance
y_train_pred = model.predict(X_train)
mse = mean_squared_error(y_train, y_train_pred)
r2 = r2_score(y_train, y_train_pred)

print("\n Model Evaluation (Training Data)")
print("   Mean Squared Error (MSE):", round(mse, 2))
print("   R² Score:", round(r2, 4))

# Showing first 10 predictions for test set in terminal:
print("\nSample Predictions (Test Data)")
for i in range(10):
    print(f"Id: {test_data['Id'].iloc[i]}, Predicted Price: ${test_predictions[i]:,.2f}")

# Visualization:
plt.scatter(y_train, y_train_pred, alpha=0.5)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Training Data: Actual vs Predicted House Prices")
plt.show()
