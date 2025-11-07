from sklearn.linear_model import LogisticRegression

from sklearn.datasets import load_iris

X,y = load_iris(return_X_y=True)

clf = LogisticRegression().fit(X,y)

clf.predict(X)