from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
import matplotlib.pyplot as plt
x_tarin , x_text = np.random.rand(100, 1) * 10, np.random.rand(100, 1) * 10
y_tarin = 2 * x_tarin + np.random.randn(100, 1) * 2
y_text = 2 * x_text + np.random.randn(100, 1) * 2
x_tarin = x_tarin.reshape(-1, 1)
x_text = x_text.reshape(-1, 1)
regressor= LinearRegression()
regressor.fit(x_tarin, x_text)
print('realyDcar',regressor)
print ('Coefficients: ', regressor.coef_)
plt.plot_date(x_tarin, x_text, color='blue')
plt.plot_date(x_tarin, regressor.coef_ * x_tarin + regressor.intercept_, '-r')
plt.xlabel("Engine size")
plt.ylabel("Emission")
plt.show ()
