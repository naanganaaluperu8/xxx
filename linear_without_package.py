import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score, mean_squared_error

np.random.seed(0)

x = np.random.rand(100,1)
y = 2 + 3*x + np.random.rand(100,1)

x_mean = np.mean(x)
y_mean = np.mean(y)

numerator = np.sum((x-x_mean)*(y-y_mean))
denominator = np.sum((x-x_mean) ** 2)

b1 = numerator / denominator

b0 = y_mean - b1*x_mean

y_predicted = b0 + b1*x

r2 = r2_score(y,y_predicted)
mse = mean_squared_error(y,y_predicted)

print("R2 score:",r2)
print("MSE score:",mse)

plt.scatter(x,y)

plt.plot(x,y_predicted)

plt.xlabel("x")
plt.ylabel("y")
plt.title("Linear Regression")

plt.show()