# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------

# Read CSV file
data = pd.read_csv("Lab10/KaggleDataset/student_performance_dataset.csv")

# Show first 5 rows
print("Dataset Preview:")
print(data.head())

# ---------------------------------------------------
# SELECT INPUT AND OUTPUT
# ---------------------------------------------------

# Input feature
x_train = data["Study Hours"].values

# Target value
y_train = data["Grades"].values

print("\nStudy Hours:")
print(x_train[:5])

print("\nGrades:")
print(y_train[:5])

# ---------------------------------------------------
# VISUALIZE DATA
# ---------------------------------------------------

plt.scatter(x_train, y_train, marker='x', c='red')

plt.title("Grades vs Study Hours")
plt.xlabel("Study Hours")
plt.ylabel("Grades")

plt.show()

# ---------------------------------------------------
# COST FUNCTION
# ---------------------------------------------------

def compute_cost(x, y, w, b):

    # Number of training examples
    m = len(x)

    # Predicted grades
    predictions = w * x + b

    # Cost calculation
    cost = (1 / (2 * m)) * np.sum((predictions - y) ** 2)

    return cost


# ---------------------------------------------------
# GRADIENT FUNCTION
# ---------------------------------------------------

def compute_gradient(x, y, w, b):

    # Number of training examples
    m = len(x)

    # Predictions
    predictions = w * x + b

    # Gradient for w
    dj_dw = (1 / m) * np.sum((predictions - y) * x)

    # Gradient for b
    dj_db = (1 / m) * np.sum(predictions - y)

    return dj_dw, dj_db


# ---------------------------------------------------
# GRADIENT DESCENT
# ---------------------------------------------------

def gradient_descent(x, y, w, b, alpha, iterations):

    for i in range(iterations):

        # Find gradients
        dj_dw, dj_db = compute_gradient(x, y, w, b)

        # Update parameters
        w = w - alpha * dj_dw
        b = b - alpha * dj_db

        # Print progress
        if i % 100 == 0:

            cost = compute_cost(x, y, w, b)

            print(
                f"Iteration {i} | Cost = {cost:.4f}"
            )

    return w, b


# ---------------------------------------------------
# TRAIN MODEL
# ---------------------------------------------------

# Starting values
w = 0
b = 0

# Learning rate
alpha = 0.001

# Number of iterations
iterations = 2000

# Train model
w, b = gradient_descent(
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

# ---------------------------------------------------
# DRAW REGRESSION LINE
# ---------------------------------------------------

predictions = w * x_train + b

plt.scatter(
    x_train,
    y_train,
    marker='x',
    c='red',
    label="Actual Data"
)

plt.plot(
    x_train,
    predictions,
    color='blue',
    label="Regression Line"
)

plt.title("Linear Regression: Study Hours vs Grades")
plt.xlabel("Study Hours")
plt.ylabel("Grades")

plt.legend()

plt.show()

# ---------------------------------------------------
# USER PREDICTION
# ---------------------------------------------------

hours = float(
    input("\nEnter study hours: ")
)

predicted_grade = w * hours + b

print(
    f"Predicted Grade = {predicted_grade:.2f}"
)