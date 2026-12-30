import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(500)
print(data)

plt.hist(data, bins = 50, edgecolor = "black")
plt.title("Basic Histogram chart")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()