import numpy as np
import matplotlib.pyplot as plt

x = [25, 30, 35]
y = ["A", "B", "C"]
plt.pie(x, labels=y, autopct = "%1.1f%%")
plt.show()