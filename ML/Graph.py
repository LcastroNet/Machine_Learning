import numpy as np
import matplotlib.pyplot as plt


# Sample data 
x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
y = np.array([2.1, 3.9, 6.2, 7.8, 10.1, 12.2, 13.8, 16.1, 18.0, 19.9])


# Calculate slope (m) and intercept (b) for degree 1 (linear)
m, b = np.polyfit(x, y, deg=1)

# Plot the data and the best fit line
plt.scatter(x, y, color='Blue', label="Data Points")
plt.plot(x, m * x + b, color="red", label=f"Best Fit: y = {m:.2f}x + {b:.2f}")


plt.title("Linear Regression With numpy & matplotlib")

plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()