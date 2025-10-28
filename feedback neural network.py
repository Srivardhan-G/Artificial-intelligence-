Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
import numpy as np

... # Sigmoid activation function and its derivative
... def sigmoid(x):
...     return 1 / (1 + np.exp(-x))
... 
... # ReLU activation function and its derivative (optional to switch)
... def relu(x):
...     return np.maximum(0, x)
... 
... # Forward propagation function
... def forward_propagation(X, weights_input_hidden, weights_hidden_output, activation='sigmoid'):
...     # Hidden layer computation
...     hidden_input = np.dot(X, weights_input_hidden)
...     if activation == 'relu':
...         hidden_output = relu(hidden_input)
...     else:
...         hidden_output = sigmoid(hidden_input)
... 
...     # Output layer computation
...     final_input = np.dot(hidden_output, weights_hidden_output)
...     final_output = sigmoid(final_input)
...     return final_output
... 
... # Sample dataset: XOR problem
... # Input (X): 2 inputs
... # Output (Y): 1 output
... X = np.array([[0,0],
...               [0,1],
...               [1,0],
...               [1,1]])
... 
... Y = np.array([[0],
...               [1],
...               [1],
...               [0]])
... 
... # Initialize weights with random values
... np.random.seed(42)
... weights_input_hidden = np.random.uniform(size=(2, 2))   # 2 input → 2 hidden neurons
... weights_hidden_output = np.random.uniform(size=(2, 1))  # 2 hidden → 1 output neuron
... 
... # Forward propagation
... output = forward_propagation(X, weights_input_hidden, weights_hidden_output, activation='sigmoid')
... 
... # Display results
... print("Input:\n", X)
... print("\nPredicted Output (before training):\n", np.round(output, 3))
