
"""
Student Exam Score Distribution

"""


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Histogram
data = np.random.normal(80, 20, 1000)

plt.hist(data, bins=30, edgecolor="Orange",
         alpha=0.7, color="#90EE90")

plt.title("Exam Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")

plt.axvline(data.mean(), color="red",
            linestyle="--", label="Mean")

plt.legend()
plt.show()

