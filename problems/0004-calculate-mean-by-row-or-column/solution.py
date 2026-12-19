import torch

def calculate_matrix_mean(matrix, mode: str) -> torch.Tensor:
    """
    Calculate mean of a 2D matrix per row or per column using PyTorch.
    Inputs can be Python lists, NumPy arrays, or torch Tensors.
    Returns a 1-D tensor of means or raises ValueError on invalid mode.
    """
    a_t = torch.as_tensor(matrix, dtype=torch.float)
    # Your implementation here
    mean=[]
    if mode=="column":
        for i,value in enumerate(matrix[0]):
            mean.append(a_t[:,i].mean())
    else:
        for i,value in enumerate(a_t):
            mean.append(value.mean())        

    return torch.tensor(mean)