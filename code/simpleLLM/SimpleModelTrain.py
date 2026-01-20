import torch
import torch.nn.functional as F
from torch.autograd import grad

y = torch.tensor([1.0]) #真实标签

X1 = torch.tensor([1.1]) #输入特征

W1 = torch.tensor([2.2],requires_grad=True) #权重参数

b = torch.tensor([0.1],requires_grad=True) # 偏置单元

z = X1 * W1 + b

a = torch.sigmoid(z) #激活函数

loss = F.binary_cross_entropy(a,y) #损失函数

grad_L_W1 = grad(loss,W1,retain_graph=True)
grad_L_b = grad(loss,b,retain_graph=True)

loss.backward()
print(W1.grad)
print(b.grad)

print(grad_L_W1)
print(grad_L_b)

