import pandas as pd
import numpy as np

# 1. Series：带标签的一维数组（类似带索引的列表）
# 创建 Series
# s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
# print(s)
# a    10
# b    20
# c    30

# print(s['b'])  # 20


#2. DataFrame：带标签的二维表格（最常用！）

# 创建 DataFrame
# data = {
#     'Name': ['Alice', 'Bob', 'Charlie'],
#     'Age': [25, 30, 35],
#     'City': ['Beijing', 'Shanghai', 'Guangzhou']
# }
# df = pd.DataFrame(data)
# print(df)
#      Name  Age      City
# 0   Alice   25   Beijing
# 1     Bob   30  Shanghai
# 2  Charlie   35  Guangzhou

# 读取 CSV
df = pd.read_csv('data.csv')
# print("前5行:")
# print(df.head())
#
# print("后3行:")
# print(df.tail(3))
#
# print("数据信息:")
# print(df.info())
#
# print("数值列的统计摘要（均值、标准差等）")
# print(df.describe())
#
# print("形状")
# print(df.shape)

# 读取 Excel
# df = pd.read_excel('data.xlsx', sheet_name='Sheet1')

# 写入 CSV
df.to_csv('output.csv', index=False)  # index=False 不保存行索引


# 选择列
# print(df['Name'])  # Series


# print(df[['Name', 'Age']])  # DataFrame

# 按标签选择（loc）

# print(df.loc[0, ['Name','Age']])     # 'Alice'
#
#
# print(df.loc[0:2, ['Name','Age']])   # 切片（包含右端点！）

# 按位置选择（iloc）
# print(df.iloc[0, 1])        # 25（第0行第1列）
# print(df.iloc[0:2, 1:3])    # 切片（不包含右端点）

# 条件选择
# print(df[df['Age'] > 28])   # 筛选年龄 > 28 的行

#4. 数据清洗（Data Cleaning）

#处理缺失值

# 检查缺失值
# print(df.isnull().sum())  # 每列缺失数量

# 删除缺失值
# df.dropna()

# 填充缺失值
df['Age'].fillna(df['Age'].mean(), inplace=True)



