from util.myDataSet import ToyDataset
from util.myModel import NeuralNetwork
import torch
#这个可以使随机数初始化可重复
# model = NeuralNetwork(50,3)
# torch.manual_seed(123)
# X = torch.rand((1, 50))
# with torch.no_grad():
#     out = torch.softmax(model(X), dim=1)
# print(out)

torch.manual_seed(123)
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

from torch.utils.data import DataLoader

train_loader = DataLoader(dataset=train_ds,batch_size=2,shuffle=True,num_workers=0)
test_loader = DataLoader(dataset=test_ds,batch_size=2,shuffle=False,num_workers=0)

for idx, (x, y) in enumerate(train_loader):
    print(f"Batch {idx+1}:", x, y)

