from sklearn.datasets import load_iris

# 加载数据
data = load_iris()

# 🔁 直接分离：X（特征） 和 y（标签）
X = data.data        # (150, 4) 特征矩阵：花萼长、宽，花瓣长、宽
y = data.target      # (150,)  标签向量：0,1,2 分别代表 setosa, versicolor, virginica

print("X shape:", X.shape)  # (150, 4)
print("y shape:", y.shape)  # (150,)
print("前5个标签:", y[:5])   # [0 0 0 0 0] → 都是 setosa