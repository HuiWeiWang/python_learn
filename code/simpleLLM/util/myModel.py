import torch.nn

class NeuralNetwork(torch.nn.Module):
    def __init__(self,num_inputs,num_outputs):
        super().__init__()

        self.layers = torch.nn.Sequential(
            #第一个隐藏层
            torch.nn.Linear(num_inputs,30),
            torch.nn.ReLU(),
            # 第二个隐藏层
            torch.nn.Linear(30,20),
            torch.nn.ReLU(),
            #输出层
            torch.nn.Linear(20,num_outputs),
        )

    def forward(self,x):
        logits = self.layers(x)
        return logits