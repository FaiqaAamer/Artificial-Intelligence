# Import NumPy for mathematical calculations and arrays
import numpy as np

# Import Matplotlib for graphs
import matplotlib.pyplot as plt

# Import our custom function load_data() from utils.py
from utils import *

# Load the dataset
# x_train = populations
# y_train = profits
x_train, y_train = load_data()


# --------------------------------------------------
# LOOK AT THE DATA
# --------------------------------------------------

# Print shape of dataset
# Example output: (68,)
# Means there are 68 data points
print("Shape of x:", x_train.shape)
print("Shape of y:", y_train.shape)


# --------------------------------------------------
# VISUALIZE DATA
# --------------------------------------------------

# Draw points on graph
# x-axis = population
# y-axis = profit
plt.scatter(x_train, y_train, marker='x', c='r')

# Graph title
plt.title("Profits vs. Population per city")

# Label y-axis
plt.ylabel("Profit in $10,000")

# Label x-axis
plt.xlabel("Population of City in 10,000s")

# Show graph window
plt.show()


# --------------------------------------------------
# COST FUNCTION
# --------------------------------------------------

def compute_cost(x, y, w, b):

    # Number of examples
    m = x.shape[0]

    # Calculate predictions
    # Formula:
    # prediction = wx + b
    predictions = w * x + b

    # Difference between prediction and actual value
    error = predictions - y

    # Square every error
    squared_error = error ** 2

    # Compute average cost
    total_cost = (1 / (2 * m)) * np.sum(squared_error)

    # Return cost
    return total_cost


# --------------------------------------------------
# TEST COST FUNCTION
# --------------------------------------------------

initial_w = 2
initial_b = 1

cost = compute_cost(
    x_train,
    y_train,
    initial_w,
    initial_b
)

print("\nCost with w=2 and b=1:")
print(cost)


# --------------------------------------------------
# GRADIENT FUNCTION
# --------------------------------------------------

def compute_gradient(x, y, w, b):

    # Number of examples
    m = x.shape[0]

    # Calculate predictions
    predictions = w * x + b

    # Derivative with respect to b
    dj_db = (1 / m) * np.sum(predictions - y)

    # Derivative with respect to w
    dj_dw = (1 / m) * np.sum((predictions - y) * x)

    # Return gradients
    return dj_dw, dj_db


# --------------------------------------------------
# TEST GRADIENT FUNCTION
# --------------------------------------------------

dj_dw, dj_db = compute_gradient(
    x_train,
    y_train,
    0,
    0
)

print("\nInitial Gradients")
print("dj_dw =", dj_dw)
print("dj_db =", dj_db)


# --------------------------------------------------
# GRADIENT DESCENT
# --------------------------------------------------

def gradient_descent(x, y, w, b, alpha, iterations):

    # Store cost history
    J_history = []

    # Repeat many times
    for i in range(iterations):

        # Find gradients
        dj_dw, dj_db = compute_gradient(
            x,
            y,
            w,
            b
        )

        # Update w
        w = w - alpha * dj_dw

        # Update b
        b = b - alpha * dj_db

        # Calculate new cost
        cost = compute_cost(
            x,
            y,
            w,
            b
        )

        # Store cost
        J_history.append(cost)

        # Print progress every 100 iterations
        if i % 100 == 0:
            print(
                f"Iteration {i}: Cost = {cost:.4f}"
            )

    return w, b, J_history


# --------------------------------------------------
# TRAIN MODEL
# --------------------------------------------------

# Start with random values
w = 0
b = 0

# Learning rate
# Controls how big each step is
alpha = 0.01

# Number of repetitions
iterations = 1500

# Train model
w, b, history = gradient_descent(
    x_train,
    y_train,
    w,
    b,
    alpha,
    iterations
)

print("\nTraining Complete")
print("Best w =", w)
print("Best b =", b)


# --------------------------------------------------
# DRAW BEST FIT LINE
# --------------------------------------------------

# Calculate predictions using learned parameters
predicted = w * x_train + b

# Create graph
plt.figure(figsize=(8, 5))

# Original training points
plt.scatter(
    x_train,
    y_train,
    marker='x',
    c='r',
    label='Training Data'
)

# Regression line
plt.plot(
    x_train,
    predicted,
    color='blue',
    label='Regression Line'
)

plt.title("Linear Regression Fit")

plt.xlabel("Population")

plt.ylabel("Profit")

plt.legend()

plt.show()


# --------------------------------------------------
# MAKE FUTURE PREDICTIONS
# --------------------------------------------------

# Population = 35,000 people
# Use 3.5 because values are stored in units of 10,000
predict1 = 3.5 * w + b

# Population = 70,000 people
predict2 = 7.0 * w + b

print("\nPredictions")

print(
    f"Profit for 35,000 people = ${predict1 * 10000:.2f}"
)

print(
    f"Profit for 70,000 people = ${predict2 * 10000:.2f}"
)