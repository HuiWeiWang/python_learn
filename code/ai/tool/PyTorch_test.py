# 1. 安装

import torch
# print(torch.__version__)
# print(torch.cuda.is_available())  # 检查 GPU


# 2. 核心概念：Tensor（张量）
# 🔥 PyTorch 的核心数据结构，类似 NumPy 的 ndarray，但支持 GPU 加速 和 自动求导

# 创建 Tensor
# x = torch.tensor([1.0, 2.0, 3.0])
# print(x.device)  # cpu

# 移动到 GPU（如果可用）
# if torch.cuda.is_available():
#     x = x.to('cuda')
    # 或 x = x.cuda()

# 与 NumPy 互转
# arr = x.cpu().numpy()  # GPU → CPU → NumPy
# print(arr)
# x2 = torch.from_numpy(arr)  # NumPy → Tensor
# print(x2)

# 3. 自动微分（Autograd）——深度学习的“引擎”
# 这就是神经网络“学习”的基础：自动计算损失对参数的梯度。

# requires_grad=True：告诉 PyTorch 需要跟踪这个变量的梯度
x = torch.tensor(2.0, requires_grad=True)
y = x ** 2 + 3 * x + 1  # y = x² + 3x + 1

# 反向传播
y.backward()  # 自动计算 dy/dx

print(x.grad)  # dy/dx = 2x + 3 = 2*2 + 3 = 7 ✅

#4. 构建神经网络（torch.nn）

import torch.nn as nn

# 定义一个简单的全连接网络
class SimpleNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(4, 10)   # 输入4维 → 隐藏层10维
        self.fc2 = nn.Linear(10, 3)   # 隐藏层 → 输出3类
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.fc2(x)
        return x

# 实例化模型
model = SimpleNet()
# print(model)

#5. 训练一个模型（完整流程）
# 我们用 Iris 数据集 做分类：

from sklearn.datasets import load_iris
from torch.utils.data import DataLoader, TensorDataset
import torch.optim as optim

# 1. 加载数据
X, y = load_iris(return_X_y=True)
X = torch.tensor(X, dtype=torch.float32)
y = torch.tensor(y, dtype=torch.long)

# 2. 创建数据加载器
dataset = TensorDataset(X, y)
loader = DataLoader(dataset, batch_size=16, shuffle=True)

# 3. 定义模型、损失函数、优化器
model = SimpleNet()
criterion = nn.CrossEntropyLoss()           # 分类损失
optimizer = optim.SGD(model.parameters(), lr=0.01)  # 随机梯度下降

# 4. 训练循环
for epoch in range(100):
    for batch_X, batch_y in loader:
        # 前向传播
        outputs = model(batch_X)
        loss = criterion(outputs, batch_y)

        # 反向传播
        optimizer.zero_grad()  # 清除旧梯度
        loss.backward()        # 计算新梯度
        optimizer.step()       # 更新参数

    if epoch % 20 == 0:
        print(f"Epoch {epoch}, Loss: {loss.item():.4f}")

# 6. 模型评估

model.eval()  # 切换到评估模式
with torch.no_grad():  # 关闭梯度计算
    outputs = model(X)
    _, predicted = torch.max(outputs, 1)
    accuracy = (predicted == y).float().mean()
    print(f"Accuracy: {accuracy:.4f}")
