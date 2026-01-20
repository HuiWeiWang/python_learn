import torch
import torch.nn.functional as F

from util.MyAccuracy import compute_accuracy
from util.myModel import NeuralNetwork
from torch.utils.data import DataLoader
from util.myDataSet import ToyDataset

X_train = torch.tensor([
    [-1.2, 3.1],
    [-0.9, 2.9],
    [-0.5, 2.6],
    [2.3, -1.1],
    [2.7, -1.5]
])
y_train = torch.tensor([0, 0, 0, 1, 1])

X_test = torch.tensor([
    [-0.8, 2.8],
    [2.6, -1.6],
])
y_test = torch.tensor([0, 1])

train_ds = ToyDataset(X_train,y_train)
test_ds = ToyDataset(X_test,y_test)

train_loader = DataLoader(dataset=train_ds,batch_size=2,shuffle=True,num_workers=0)
test_loader = DataLoader(dataset=test_ds,batch_size=2,shuffle=False,num_workers=0)

torch.manual_seed(123)
model = NeuralNetwork(2,2)
#使用GPU进行训练
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = model.to(device)
optimizer = torch.optim.SGD(model.parameters(),lr=0.5)

num_epochs = 3
for epoch in range(num_epochs):
    model.train()
    for batch_index,(features,labels) in enumerate(train_loader):
        #将数据转移到GPU上进行计算
        features,labels = features.to(device),labels.to(device)
        #训练模型
        logits = model(features)
        #计算损失函数
        loss = F.cross_entropy(logits,labels)

        optimizer.zero_grad()
        loss.backward() #根据模型参数计算损失的梯度
        optimizer.step() #优化器使用梯度更新模型参数

        #打印日志
        print(f"Epoch: {epoch+1:03d}/{num_epochs:03d}"
              f"| Batch {batch_index:03d}/{len(train_loader):03d}"
              f"| Train loss:{loss:.2f}")
    model.eval()
with torch.no_grad():
    outputs = model(X_train)
#不使用科学计数法显示小数
torch.set_printoptions(sci_mode=False)
#对输出结果做softmax操作，使其转化为概率
probas = torch.softmax(outputs, dim=1)
#对输出结果做argmax操作，使其转化为类别标签
predictions = torch.argmax(probas, dim=1)

print(predictions)
print(predictions == y_train)
print(torch.sum(predictions == y_train))

print(compute_accuracy(model, train_loader))

#保存模型
torch.save(model.state_dict(), "model.pth")

#从磁盘中加载模型
model.load_state_dict(torch.load("model.pth"))



