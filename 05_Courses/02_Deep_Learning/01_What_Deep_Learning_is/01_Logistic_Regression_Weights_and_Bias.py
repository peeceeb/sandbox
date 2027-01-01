import numpy as np
from sklearn.linear_model import LogisticRegression

# the video's student table: study, play and sleep hours, pass (1) or fail (0)
X = np.array([[7, 3, 7], [2, 5, 8], [4, 3, 7]])
y = np.array([1, 0, 1])


model = LogisticRegression(random_state=0).fit(X, y)   # a classical ML model
w, b = model.coef_[0], model.intercept_[0]             # its learned weights and bias
print("weights:", np.round(w, 3), "\nbias:", round(float(b), 3))

z = X[0] @ w + b                     # weighted sum + bias for the row 7, 3, 7
neuron = 1 / (1 + np.exp(-z))         # sigmoid activation


print("neuron by hand:     ", round(float(neuron), 4))
print("logistic regression:", round(float(model.predict_proba(X[:1])[0, 1]), 4))