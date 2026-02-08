import tiktoken
import torch
import DummyGPTModel
from torch import nn
from LayerNorm import LayerNorm
from Generator import generate_text_simple

tokenizer = tiktoken.get_encoding("gpt2")
batch = []
txt1 = "Every effort moves you"
txt2 = "Every day holds a"

batch.append(torch.tensor(tokenizer.encode(txt1)))
batch.append(torch.tensor(tokenizer.encode(txt2)))
batch = torch.stack(batch, dim=0)

GPT_CONFIG_124M = {
    "vocab_size": 50257,     # 词汇表大小
    "context_length": 1024,  # 上下文长度
    "emb_dim": 768,          # 嵌入维度
    "n_heads": 12,           # 注意力头的数量
    "n_layers": 12,          # 层数
    "drop_rate": 0.1,        # dropout率
    "qkv_bias": False        # 查询-键-值偏置
}

# torch.manual_seed(123)
# model = DummyGPTModel(GPT_CONFIG_124M)
# logits = model(batch)
# print("Output shape:", logits.shape)
# print(logits)

torch.manual_seed(123)
batch_example = torch.randn(2,5)
# print(batch_example)
# layer = nn.Sequential(nn.Linear(5,6),nn.ReLU())
# out = layer(batch_example)
# # print(out)
# mean = out.mean(dim=-1, keepdim=True)
# var = out.var(dim=-1, keepdim=True)
# out_norm = (out - mean) / torch.sqrt(var)
# mean = out.mean(dim=-1, keepdim=True)
# var = out.var(dim=-1, keepdim=True)
# torch.set_printoptions(sci_mode=False)
# print("Mean:\n", mean)
# print("Variance:\n", var)

# ln = LayerNorm(emb_dim=5)
# out_in = ln(batch_example)
# mean = out_in.mean(dim=-1,keepdim=True)
# var = out_in.var(dim=-1,unbiased=False,keepdim=True)
# print("Mean:\n",mean)
# print("Variance:\n",var)
# from FeedForward import FeedForward
#
# ffn = FeedForward(GPT_CONFIG_124M)
# x = torch.rand(2,3,768)
# out = ffn(x)
# print(out.shape)

# from TransformerBlock import TransformerBlock
# torch.manual_seed(123)
# x = torch.rand(2,4,768)
# block = TransformerBlock(GPT_CONFIG_124M)
# output = block(x)
#
# print("Input shape:",x.shape)
# print("Out shape",output.shape)

from GPTModel import GPTModel
torch.manual_seed(123)
model = GPTModel(GPT_CONFIG_124M)
#
# out = model(batch)
# # print("Input batch:\n", batch)
# # print("\nOutput shape:", out.shape)
# # print(out)
#
# total_params = sum(p.numel() for p in model.parameters())
# print(f"Total number of parameters: {total_params:,}")
#
# total_size_bytes = total_params * 4  # Assuming 4 bytes per parameter (float32)
# total_size_gb = total_size_bytes / (1024 ** 2)  # Convert to GB
# print(f"Total model size: {total_size_gb:.2f} MB")

start_context = "Hello, I am"
encoded = tokenizer.encode(start_context)
# print("Encoded input:", encoded)
encoded_tensor = torch.tensor(encoded).unsqueeze(0)  # Add batch dimension
# print("Encoded tensor shape:", encoded_tensor.shape)

model.eval()
out = generate_text_simple(
    model=model,
    idx=encoded_tensor,
    max_new_tokens=6,
    context_size=GPT_CONFIG_124M["context_length"]
)
decoded_text = tokenizer.decode(out.squeeze(0).tolist())
print(decoded_text)