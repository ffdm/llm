import torch

def LayerNormTorch(x):
    print(x)
    print(x.sum())
    print(type(x))
    print(dir(torch.Tensor))
    return x

def LayerNorm(x):
    print(len(x))
    return x

if __name__ == "__main__":
    x = 5
    x = torch.Tensor([[5, 4, 3], [2,1,4]])
    print(LayerNormTorch(x))
    print(type(NotImplemented))
