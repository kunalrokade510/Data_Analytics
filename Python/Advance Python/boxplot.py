import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(500)
plt.boxplot(data)
plt.show()