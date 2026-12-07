import numpy as np

#Dataset (XOR truth table)
x = np.array([[0,0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

# Activation function and its derivative
def sigmoid(z):
    return 1 / (1 + np.exp(-z));

def sigmoid_derivative(a):
    return a * (1 - a)

# Initialize weights and biases (2 inputs, 4 hidden neurons, 1 output)
np.random.seed(42)

#Weight 1 
w1 = np.random.randn(2, 4)
#Weight
w2 = np.random.randn(4, 1)


# Bias 1
b1 = np.zeros((1, 4))
# Bias 2 
b2 = np.zeros((1, 1))

# Defining variables
learning_Rate = 0.5
epochs = 5000

# Training loop 
for epoch in range(epochs):
    
    # Forward propagation
    Z1 = np.dot(x, w1) + b1
    A1 = sigmoid(Z1)

    Z2 = np.dot(A1, w2) + b2
    A2 = sigmoid(Z2) # Final prediction


    # Backpropagation (Chain Rule)
    error = A2 - y
    dz2 = error * sigmoid_derivative(A2);
    dw2 = np.dot(A1.T, dz2)
    db2 = np.sum(dz2, axis=0, keepdims=True)


    dZ1 = np.dot(dz2, w2.T) * sigmoid_derivative(A1)
    dW1 = np.dot(x.T, dZ1)
    db1 = np.sum(dZ1, axis=0, keepdims=True)


    #Gradient descent parameter update
    w2 -= learning_Rate * dw2
    b2 -= learning_Rate * db2 
    w1 -= learning_Rate * dW1
    b1 -= learning_Rate * db1

print(" Predictions after training:")
print(np.round(A2, 3))