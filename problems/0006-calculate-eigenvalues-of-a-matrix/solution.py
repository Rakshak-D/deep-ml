import torch
from math import sqrt
def calculate_eigenvalues(matrix: torch.Tensor) -> torch.Tensor:
    """
    Compute eigenvalues of a 2x2 matrix using PyTorch.
    Input: 2x2 tensor; Output: 1-D tensor with the two eigenvalues in descending order (highest to lowest).
    """
    # Your implementation here
    a=matrix[0][0]
    b=matrix[0][1]
    c=matrix[1][0]
    d=matrix[1][1]

    trace=a+d
    det=a*d - b*c
    disc=sqrt(trace*trace - 4*1*det)
    e1=(trace+disc)/2
    e2=(trace-disc)/2

    if e1 > e2:
        return torch.tensor([e1,e2])
    return torch.tensor([e2,e1])    

