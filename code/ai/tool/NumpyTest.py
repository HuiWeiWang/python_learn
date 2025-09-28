import numpy as np

# 从列表创建
# arr = np.array([1, 2, 3])
# print(arr)        # [1 2 3]
# print(type(arr))  # <class 'numpy.ndarray'>
# print(arr.shape)
#查看维度的方式
# print("ndim查看数据维度：",arr.ndim)
# print("shape查看数据维度：",len(arr.shape))
# print("size数据总大小：",arr.size)

# 创建常见数组
# ze = np.zeros(3)  # [0. 0. 0.]
# print(ze)
#
# on = np.ones((2, 3))       # 2x3 的 1 矩阵
# print(on)
#
# ey = np.eye(3)             # 3x3 单位矩阵
# print(ey)
#
# ra = np.arange(0, 10, 2)   # [0 2 4 6 8]  # 类似 range
# print(ra)
#
# lin = np.linspace(0, 1, 5)  # [0.  0.25 0.5 0.75 1. ]  # 等差数列
# print(lin)

#2. 数组属性

# arr = np.array([[1, 2, 3], [4, 5, 6]])
#
# print(arr.shape)    # (2, 3)  → 2行3列
# print(arr.ndim)     # 2       → 二维
# print(arr.size)     # 6       → 总元素数
# print(arr.dtype)    # int64   → 数据类型

# 3. 数据类型（dtype）
# fl = np.array([1, 2, 3], dtype=np.float32)  # 强制 float32
# print(fl)
# ins = np.array([1.1, 2.2], dtype=np.int32)   # 截断为 [1, 2]
# print(ins)


# 三、数组操作
# 1. 索引与切片（支持多维）

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6],
#                 [7, 8, 9]])
#
# print(arr[0, 1])     # 2       → 第0行第1列
# print(arr[1, :])     # [4 5 6] → 第1行全部
# print(arr[:, 2])     # [3 6 9] → 第2列全部
# print(arr[0:2, 1:3]) # [[2 3],
#                      #  [5 6]]

#2. 向量化运算（无需循环！）

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])
#
# print(a + b)        # [5 7 9]
# print(a * b)        # [4 10 18]  → 逐元素相乘
# print(a ** 2)       # [1 4 9]
# print(np.sqrt(a))   # [1. 1.414 1.732]

# 3. 广播机制（Broadcasting） 不同形状的数组也能运算，NumPy 会自动“扩展”小数组：

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6]])
#
# scalar = 10
# print(arr + scalar)  # [[11 12 13],
#                      #  [14 15 16]]

# 一维数组广播到二维
# vec = np.array([1, 0, 1])
# print(arr + vec)     # [[2 2 4],
#                      #  [5 5 7]]

#4. 常用数学函数

# arr = np.array([1, 2, 3, 4])
#
# np.sum(arr)      # 10
# np.mean(arr)     # 2.5
# np.std(arr)      # 标准差
# np.max(arr)      # 4
# np.argmax(arr)   # 3  → 最大值索引
# np.exp(arr)      # [2.7, 7.4, 20.1, 54.6]
# np.log(arr)      # [0, 0.69, 1.1, 1.39]


#四、矩阵与线性代数（大模型必备！）

# 创建矩阵
# A = np.array([[1, 2],
#               [3, 4]])
# B = np.array([[5, 6],
#               [7, 8]])
#
# # 矩阵乘法（不是 *！）
# C = np.dot(A, B)        # 或 A @ B
# print(C)  # [[19 22],
#           #  [43 50]]
#
# # 转置
# A.T  # [[1 3],
#      #  [2 4]]
#
# # 逆矩阵
# np.linalg.inv(A)
#
# # 特征值分解（PCA、SVD 基础）
# eigenvals, eigenvecs = np.linalg.eig(A)

#广播机制



