import matplotlib.pyplot as plt
import numpy as np

x = [1,2,3,5,10]
y = [10,37,23,15,25]

plt.plot(x, y, color = "green", linewidth = 3, linestyle = "--", marker = "o")
plt.title("Basic Line chart")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()