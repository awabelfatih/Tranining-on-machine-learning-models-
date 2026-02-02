from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import pandas as pd 
import matplotlib_inline as plt 

#from sklean.linear_model import LinearRegression
#X_tarin_1 = X_tarin [:,0] 
X_train_1, X_test_1, y_train_1, y_test_1 = train_test_split(X_tarin_1, X_test_1, test_size=0.2, random_state=42)
x_train_2 , x_test_2, y_train_2, y_test_2 = train_test_split(X_text, y_text, test_size=0.2, random_state=42)

# Split the dataset into training and testing sets
# Assuming you have a DataFrame 'df' with features and targetbuiltins.float
# Example:
# X = df[['feature1', 'feature2']].values
# y = df[['target1', 'target2']].values
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Prepare variables for plotting and model fitting
# Fit second regression model
X = pd.DataFrame({
    'feature1': x_tarin.flatten(),
    'feature2': x_text.flatten()
})
y = pd.DataFrame({
    'target1': y_tarin.flatten(),
    'target2': y_text.flatten()
})
regressor_2 = LinearRegression()
regressor_2.fit(X_train[:, 1].reshape(-1, 1), y_train[:, 1])
coef_2 = regressor_2.coef_
intercept_2 = regressor_2.intercept_
regressor_1 = linear_model.LinearRegression()
regressor_1 .fit(X_train_1, y_train_1)# ADD CODE
coef_1 = regressor_1.coef_1 # ADD CODE
intercept_1 =regressor_1.intercept_1 ()# 
plt.scatter(x_train_1, y_train_1, color='blue') # ADD CODE, y_train,  color='blue'
plt.plot(x_train_1, coef_1[0] * X_train_1 + intercept_1, '-r')   # ADD CODE, coef_1[0] * X_train_1 + intercept_1, '-r'
plt.xlabel("Engine size")
plt.ylabel("Emission")
X_test_1 = X_text[:,0]
plt.scatter(X_text_1,Y_text_1,color ='blue')#ADD CODE, y_test,  color='blue')
plt.plot(X_text_1, coef_1 *X_text_1 + intercept_1,'-r')# ADD CODE, coef_1[0] * # ADD CODE + intercept_1, '-r')
plt.xlabel("Engine size")
plt.ylabel("CO2 Emission")
X_test_2 = X_test[:,1]
plt.scatter(X_test_2, Y_text, color ='blue') 
plt.plot(X_test_2,X_test_2 * coef_2 + intercept_2,'-r') # ADD CODE, '-
plt.title("Linear Regression Model")
plt.show () 
