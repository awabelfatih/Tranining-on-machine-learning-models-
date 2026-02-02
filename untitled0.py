# -*- coding: utf-8 -*-
"""
Created on Mon Sep 22 14:42:51 2025

@author: user
"""
import pandas as pd 
import numpy as nd 
import seaborn as sns 
import matplotlib.pyplot   as plt 
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings("ignore")

# prepar  the data 
# load  csv data from panda
data=pd.read_csv(r"C:\Users\user\Desktop\zara\electric_vehicles_spec_2025.csv.csv")

 
print(data.info())
print(data.isnull().sum())
print(data.describe())
print(data.columns)
print(data.dtypes)
print(data.shape)
print(data .nunique())
print (data.head())
# define data and target 
x =  data.drop('target_column',axis=1)
y = data ['electric_vehicles ']
x_tarin, x_test , y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
# use  KNeighborsClassifier
knn =KNeighborsClassifier (n_neighbors= '100')

knn.fit(x_test,y_train)

print('KNeighborsClassifier')
# visualation the data 
sns.set_theme(style="darkgrid")
tips  =sns.load_dataset("tips")
sns.relplot(data=tips, x="total_bill", y="tip")
plt.figure(figsize=(10, 6))
plt.x_bar ()
plt.y_bar () 
plt.title ('electric_ vehicles')
plt.show()
