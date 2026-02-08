import torch

from SelfAttention_v2 import SelfAttention_v2
from CausalAttention import CausalAttention
from MultiHeadAtteionWrapper import MultiHeadAttentionWrapper
from code.simpleLLM.framework.MultiHeadAttention import MultiHeadAttention

torch.manual_seed(789)
inputs = torch.tensor(
  [[0.43, 0.15, 0.89], # Your     (x^1)
   [0.55, 0.87, 0.66], # journey  (x^2)
   [0.57, 0.85, 0.64], # starts   (x^3)
   [0.22, 0.58, 0.33], # with     (x^4)
   [0.77, 0.25, 0.10], # one      (x^5)
   [0.05, 0.80, 0.55]] # step     (x^6)
)
d_in = inputs.shape[1]
d_out = 2

# sa_v1 = SelfAttention_v1(d_in, d_out)
# print(sa_v1(inputs))

sa_v2 = SelfAttention_v2(d_in, d_out)
# print(sa_v2(inputs))

#获取sa_v2的注意力权重

query = sa_v2.W_query(inputs)
keys = sa_v2.W_key(inputs)
atten_scores = query @ keys.T
atten_weights = torch.softmax(atten_scores/keys.shape[-1]**0.5,dim=-1)
# print(atten_weights)

context_length = atten_scores.shape[0]

#创建掩码方式一
mask_simple = torch.tril(torch.ones(context_length, context_length))
# print(mask_simple)

masked_simple = atten_weights*mask_simple
# print(masked_simple)

row_sums = masked_simple.sum(dim=-1, keepdim=True)
masked_simple_norm = masked_simple / row_sums
# print(masked_simple_norm)

#创建掩码方式二
mask = torch.triu(torch.ones(context_length, context_length), diagonal=1)
masked = atten_scores.masked_fill(mask.bool(), -torch.inf)
# print(masked)
attn_weights = torch.softmax(masked / keys.shape[-1]**0.5, dim=1)
# print(attn_weights)
# context_vec = attn_weights @ values

#自注意力机制
batch = torch.stack((inputs,inputs),dim=0)
torch.manual_seed(123)
context_length = batch.shape[1] # 这是词元的数量
ca = CausalAttention(d_in, d_out, context_length, 0.0)
context_vecs = ca(batch)
print("context_vecs.shape:", context_vecs.shape)

#多头注意力机制
d_in, d_out = 3, 2
mha = MultiHeadAttentionWrapper(
    d_in, d_out, context_length, 0.0, num_heads=2
)
context_vecs = mha(batch)

# print(context_vecs)
# print("context_vecs.shape:", context_vecs.shape)

#高性能多头注意力机制

torch.manual_seed(123)
batch_size, context_length, d_in = batch.shape
d_out = 2
mha = MultiHeadAttention(d_in, d_out, context_length, 0.0, num_heads=2)
context_vecs = mha(batch)
print(context_vecs)
print("context_vecs.shape:", context_vecs.shape)
