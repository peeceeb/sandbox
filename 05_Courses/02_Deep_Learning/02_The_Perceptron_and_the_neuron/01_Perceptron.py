import numpy as np
import sklearn

# the video's student table: study, play and sleep hours, pass (1) or fail (0)
X = np.array([[7, 3, 7], [2, 5, 8], [4, 3, 7]])
y = np.array([1, 0, 1])

def step(z):
    return (z > 0).astype(int)     # 1 when z > 0, else 0

def predict(X, w, b):
    return step(X @ w + b)          # step 1: sum, step 2: activation

def train(lr, epochs=3):
    w,b = np.zeros(3), 0.0
    for epoch in range(1, epochs+1):
        for xi,yi in zip(X,y):
            error = yi - predict(xi, w, b)
            w=w+lr*error*xi
            b=b+lr*error
        print("epoch", epoch,
              "w", np.round(w,2),
              "b", round(b,2),
              "predictions", predict(X,w,b))
    return w, b

w,b = train(lr=0.1)

print("weights\n",w)
print("bias\n",b)



from sklearn.linear_model import Perceptron
clf = Perceptron(shuffle=False, random_state=0).fit(X, y)   # the same rule, learning rate 1
print("scikit-learn w", clf.coef_[0], "b", clf.intercept_[0], "predictions", clf.predict(X))