import torch

def vector_sum(a: torch.Tensor):
    """Sum elements of a via a dot product with a ones vector (no torch.sum)."""
    # Your code here
    sum=0
    for i in a:
        sum=sum+i.item()

    return torch.tensor(sum)    
