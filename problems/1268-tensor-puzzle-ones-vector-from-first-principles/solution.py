import torch

def ones(n: int) -> torch.Tensor:
    """Return a length-n float vector of ones without calling torch.ones."""
    # Your code here
    ones=[]
    for i in range(n):
        ones.append(1)
    return torch.tensor(ones)    
