import torch

x = torch.tensor([[ 1.0, 2.0, 4.0 ],
                  [5.0, 8.0, 14.0]])


#Returns as list of graduent tensor (one per dimension by default)
grad_dim0, grad_dim1 = torch.gradient(x)


# Or along a single dimension
grad_cols = torch.gradient(x, dim=1)


print("grad_dim0: " + str(grad_dim0) + "\n")
print("grad_dim1: " + str(grad_dim1) + "\n" )
print("Grad_cols: " + str(grad_cols) + "\n" )