# -*- coding: utf-8 -*-
"""
Created on Sat Sep  6 18:25:40 2025

@author: user
"""

import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
from sklearn.model_selection import train_test_split 
from sklearn.neighbors import KNeighborsRegressor 
from sklearn. linear_model import LinearRegression 
carsales =pd.read_csv(r"C:\Users\user\Desktop\zara\Car_sales.csv")
 # EDA
print(carsales.info())
print(carsales.isnull().sum())
print(carsales.describe())
print(carsales.columns)
print(carsales.dtypes)
print(carsales.shape)
print(carsales.nunique())
print(carsales.corr())
plt.figure(figsize=(10, 6))
sns.heatmap(carsales.corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap')
plt.show()
# define Car_Sales and traget 
X = carsales.drop('target_column',axis=1)
y= carsales['target_column']
# split data 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
lr = LinearRegression()
lr.fit(X_train, y_train)
print("Linear Regression score:", lr.score(X_test, y_test))
# K-Nearest Neighbors Regression
knn = KNeighborsRegressor(n_neighbors=5)
knn.fit(X_train, y_train)
print("KNN Regression score:", knn.score(X_test, y_test))


