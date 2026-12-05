import autograd.numpy as np #Use autograd wrapped numpy
from autograd import grad


#Define a scalar-valued function taking a numpy array
def loss_fn(W):
    x = np.array([[ 1.0, 2.0 ], [3.0, 4.0]])
    y = np.array([1.0, 0.0])

    preds = np.dot(x, W)
    return np.mean(( preds - y) **2)

#Create the gradient function with respect to w
grad_loss = grad(loss_fn);

w = np.array( [ 0.5, -0.5] );

print("Graient: " + str(grad_loss(w)) );