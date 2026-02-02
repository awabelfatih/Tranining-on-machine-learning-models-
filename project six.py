from sklearn.neighbores import KNeighboresClassifire 
import numpy as np 
x_new =np.array ([[122.4, 3.5, 1.2, 0.5],
                  [122.4, 3.5, 1.2, 0.5],
                    [122.4, 3.5, 1.2, 0.5],
                    [122.4, 3.5, 1.2, 0.5]])
y_pred = np.array ([0, 1, 0, 1])
knn = KNeighboresClassifier(n_neighbores=1000)
knn.fit()
knn.predict(x_new)
print(knn.predict(x_new))
print(knn.predict_proba(x_new))
print(knn.predict_proba(x_new)[:, 1])
print(knn.predict_proba(x_new)[:, 0])