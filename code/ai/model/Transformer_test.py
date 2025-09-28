import torch
import torch.nn as nn
import math


class PositionalEncoding(nn.Module):
    def __init__(self, d_model, max_len=5000):
        super().__init__()
        pe = torch.zeros(max_len, d_model)
        position = torch.arange(0, max_len, dtype=torch.float).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2).float() * (-math.log(10000.0) / d_model))
        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)
        pe = pe.unsqueeze(0)  # (1, max_len, d_model)
        self.register_buffer('pe', pe)

    def forward(self, x):
        # x: (batch, seq_len, d_model)
        return x + self.pe[:, :x.size(1)]


class TransformerBlock(nn.Module):
    def __init__(self, embed_dim, num_heads, ff_hidden_dim):
        super().__init__()
        self.attention = nn.MultiheadAttention(embed_dim, num_heads)
        self.norm1 = nn.LayerNorm(embed_dim)
        self.norm2 = nn.LayerNorm(embed_dim)

        self.ff = nn.Sequential(
            nn.Linear(embed_dim, ff_hidden_dim),
            nn.ReLU(),
            nn.Linear(ff_hidden_dim, embed_dim)
        )

    def forward(self, x):
        # x: (seq_len, batch, embed_dim) for MultiheadAttention
        attn_out, _ = self.attention(x, x, x)
        x = self.norm1(x + attn_out)

        ff_out = self.ff(x)
        x = self.norm2(x + ff_out)
        return x


class SimpleTransformer(nn.Module):
    def __init__(self, vocab_size, embed_dim, num_heads, num_layers, seq_len, num_classes):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim)
        self.pos_encoding = PositionalEncoding(embed_dim, seq_len)

        self.blocks = nn.ModuleList([
            TransformerBlock(embed_dim, num_heads, embed_dim * 4)
            for _ in range(num_layers)
        ])

        self.fc = nn.Linear(embed_dim, num_classes)
        self.dropout = nn.Dropout(0.1)

    def forward(self, x):
        # x: (batch, seq_len) -> (batch, seq_len, embed_dim)
        x = self.embedding(x)
        x = self.pos_encoding(x)
        x = x.transpose(0, 1)  # (seq_len, batch, embed_dim)

        for block in self.blocks:
            x = block(x)

        # 取 [CLS] 位置或平均池化
        x = x.mean(dim=0)  # (batch, embed_dim)
        return self.fc(x)


# 使用示例
model = SimpleTransformer(
    vocab_size=10000,
    embed_dim=128,
    num_heads=8,
    num_layers=2,
    seq_len=128,
    num_classes=2
)

# 模拟输入：批次大小=4，序列长度=10
input_ids = torch.randint(0, 10000, (4, 10))
output = model(input_ids)
print(f"输出形状: {output.shape}")  # (4, 2) -> 2个类别



