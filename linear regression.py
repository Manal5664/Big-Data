# Simple linear regression example for weekly car sales (Model TZ)

import matplotlib.pyplot as plt
import numpy as np

# Generate synthetic weekly data
weeks = np.arange(1, 53)
sales_week1 = 1000
sales = sales_week1 + 0.001 * weeks * sales_week1  # linear assumption

# Fit linear regression (degree 1)
coeffs = np.polyfit(weeks, sales, 1)
regression_line = np.polyval(coeffs, weeks)

# Plot
plt.figure()
plt.scatter(weeks, sales)
plt.plot(weeks, regression_line)
plt.xlabel("Week of the Year")
plt.ylabel("Weekly Sales (TZ Model)")
plt.title("Simple Linear Regression: Weekly Sales of TZ Model")
plt.show()

coeffs
