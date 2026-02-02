import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# Example DataFrame (replace with your actual data)
# df = pd.DataFrame({
#     'feature1': [...],
#     'feature2': [...],
#     'target1': [...],
#     'target2': [...]
# })

# Prepare features and targets
X = df[['feature1', 'feature2']].values
y = df[['target1', 'target2']].values
print (x,y)
# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model for target1 vs feature1
regressor_1 = LinearRegression()
regressor_1.fit(X_train[:, [0]], y_train[:, 0])
coef_1 = regressor_1.coef_[0]
intercept_1 = regressor_1.intercept_

# Model for target2 vs feature2
regressor_2 = LinearRegression()
regressor_2.fit(X_train[:, [1]], y_train[:, 1])
coef_2 = regressor_2.coef_[0]
intercept_2 = regressor_2.intercept_

# Plot target1 vs feature1
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.scatter(X_train[:, 0], y_train[:, 0], color='blue', label='Train')
plt.scatter(X_test[:, 0], y_test[:, 0], color='green', label='Test')
plt.plot(X_train[:, 0], regressor_1.predict(X_train[:, [0]]), '-r', label='Fit')
plt.xlabel("feature1")
plt.ylabel("target1")
plt.title("Regression: target1 vs feature1")
plt.legend()

# Plot target2 vs feature2
plt.subplot(1, 2, 2)
plt.scatter(X_train[:, 1], y_train[:, 1], color='blue', label='Train')
plt.scatter(X_test[:, 1], y_test[:, 1], color='green', label='Test')
plt.plot(X_train[:, 1], regressor_2.predict(X_train[:, [1]]), '-r', label='Fit')
plt.xlabel("feature2")
plt.ylabel("target2")
plt.title("Regression: target2 vs feature2")
plt.legend()

plt.tight_layout()
plt.show()