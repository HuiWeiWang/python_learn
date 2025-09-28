import matplotlib.pyplot as plt
# 在 Jupyter 中使用：让图像内联显示
# %matplotlib inline

import numpy as np

# 折线图（Line Plot）——显示趋势



# x = np.linspace(0, 10, 100)
# y = np.sin(x)
#
# plt.plot(x, y, label='sin(x)')
# plt.xlabel('X 轴')
# plt.ylabel('Y 轴')
# plt.title('正弦函数')
# plt.legend()
# plt.grid(True)
# plt.show()

# 散点图（Scatter Plot）——显示相关性
# np.random.seed(42)
# x = np.random.randn(100)
# y = 2 * x + np.random.randn(100) * 0.5
#
# plt.scatter(x, y, alpha=0.7, c='red', s=30)  # s: 大小, alpha: 透明度
# plt.xlabel('X')
# plt.ylabel('Y')
# plt.title('散点图：正相关')
# plt.show()

#柱状图（Bar Plot）——比较类别

# categories = ['A', 'B', 'C', 'D']
# values = [23, 45, 56, 78]
#
# plt.bar(categories, values, color=['red', 'blue', 'green', 'orange'])
# plt.title('柱状图示例')
# for i, v in enumerate(values):
#     plt.text(i, v + 1, str(v), ha='center')  # 添加数值标签
# plt.show()

# 直方图（Histogram）——看分布

# data = np.random.randn(1000)
# plt.hist(data, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
# plt.title('正态分布直方图')
# plt.xlabel('数值')
# plt.ylabel('频数')
# plt.show()

#子图（Subplots）——多图并列

# x = np.linspace(0, 10, 100)
# y = np.sin(x)
#
# fig, axes = plt.subplots(2, 2, figsize=(10, 8))  # 2x2 网格
#
# axes[0,0].plot(x, np.sin(x))
# axes[0,0].set_title('Sin')
#
# axes[0,1].plot(x, np.cos(x))
# axes[0,1].set_title('Cos')
#
# axes[1,0].scatter(x[:50], np.sin(x[:50]))
# axes[1,0].set_title('Scatter')
#
# axes[1,1].hist(np.random.randn(500), bins=20)
# axes[1,1].set_title('Hist')
#
# plt.tight_layout()  # 自动调整间距
# plt.show()

#Seaborn：高级统计可视化

import seaborn as sns
sns.set_style("whitegrid")  # 设置主题

# 假设有时间序列数据
import pandas as pd

x = np.linspace(0, 10, 100)
y = np.sin(x)

# dates = pd.date_range('20230101', periods=100)
# data = pd.DataFrame({
#     'Date': dates,
#     'Value': np.cumsum(np.random.randn(100))
# })
#
# sns.lineplot(data=data, x='Date', y='Value')
# plt.title('Seaborn 折线图')
# plt.show()

# 使用 Pandas DataFrame
# df = pd.DataFrame({
#     'Height': np.random.normal(170, 10, 100),
#     'Weight': np.random.normal(65, 15, 100),
#     'Gender': np.random.choice(['Male', 'Female'], 100)
# })
#
# sns.scatterplot(data=df, x='Height', y='Weight', hue='Gender', alpha=0.7)
# plt.title('身高 vs 体重（按性别着色）')
# plt.show()

# Seaborn 会自动计算均值和置信区间
# df = pd.DataFrame({
#     'Height': np.random.normal(170, 10, 100),
#     'Weight': np.random.normal(65, 15, 100),
#     'Gender': np.random.choice(['Male', 'Female'], 100)
# })
# sns.barplot(data=df, x='Gender', y='Height')
# plt.title('不同性别的平均身高')
# plt.show()



