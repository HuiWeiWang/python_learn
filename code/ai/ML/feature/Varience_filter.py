import numpy as np

#构造特征
a = np.random.randn(100)
print(np.var(a))

b = np.random.normal(5,0.1,100)
print(np.var(b))

#构造特征向量

X = np.vstack((a,b)).T

print(X)
print(X.shape)

#低方差过滤
from sklearn.feature_selection import VarianceThreshold

vt = VarianceThreshold(0.01)

X_filter = vt.fit_transform(X)

print(X_filter)

print(X_filter.shape)

