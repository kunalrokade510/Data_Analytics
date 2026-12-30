import matplotlib.pyplot as plt
import numpy as np

x = ["a", "b", "c", "d", "e"]
y = [10,37,23,15,25]

plt.bar(x, y, color = "red")
plt.title("BarChart")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()