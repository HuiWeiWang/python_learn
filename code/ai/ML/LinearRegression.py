import numpy as np
from sklearn import linear_model

#生成数据集
x = np.array([[1],[2]])

y = np.array([[3],[6]])
print(x)
print(y)

#数据集绘制
# plt.scatter(x,y)
# plt.show()

#线性回归模型
model = linear_model.LinearRegression()

#训练
model.fit(x,y)

# 预测
y_pred = model.predict(np.array([[100]]))
print(y_pred)