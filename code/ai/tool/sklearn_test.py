import sklearn
print(sklearn.__version__)  # 检查版本

#机器学习标准流程
# A[原始数据] --> B[数据清洗]
# B --> C[特征工程]
# C --> D[选择模型]
# D --> E[训练 fit()]
# E --> F[预测 predict()]
# F --> G[评估 score()]
# G --> H[调参]
# H --> E

from sklearn.datasets import load_iris
import pandas as pd

# 1. 加载数据
# 加载内置数据集
data = load_iris()
X = data.data      # 特征：(150, 4) → 花萼长宽、花瓣长宽
y = data.target    # 标签：(150,)  → 0=setosa, 1=versicolor, 2=virginica


# 转成 DataFrame 更好操作
df = pd.DataFrame(X, columns=data.feature_names)
df['species'] = data.target_names[y]
print(df.head())

# 2. 数据探索与可视化
import seaborn as sns
import matplotlib.pyplot as plt

sns.pairplot(df, hue='species')
plt.show()

# 3. 数据预处理
# 分割训练集/测试集

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y  # 分层抽样
)

#特征缩放（Feature Scaling）

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)  # 学习均值/方差并转换
X_test_scaled = scaler.transform(X_test)        # 只转换，不重新学习


# 4. 选择并训练模型 示例：KNN 分类器

from sklearn.neighbors import KNeighborsClassifier

# 创建模型
knn = KNeighborsClassifier(n_neighbors=3)

# 训练模型
knn.fit(X_train_scaled, y_train)

# 5. 预测与评估

# 预测
y_pred = knn.predict(X_test_scaled)

# 评估
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

print("准确率:", accuracy_score(y_test, y_pred))
print("\n分类报告:")
print(classification_report(y_test, y_pred))

# 混淆矩阵
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', xticklabels=data.target_names, yticklabels=data.target_names)
plt.ylabel('真实')
plt.xlabel('预测')
plt.show()