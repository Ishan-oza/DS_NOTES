# output.csv has the median_house_value in the last column
# input(copy 1).csv has the 2nd last column of median_house_value
# we have to compare them

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


data_real = pd.read_csv("input(copy 1).csv")
data_predicted = pd.read_csv("output.csv")

x = data_real["median_house_value"]
y = data_predicted["median_house_value"]

mae = mean_absolute_error(x, y)
mse = mean_squared_error(x, y)
rmse = np.sqrt(mse)
r2 = r2_score(x, y)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)

plt.hist(data_real["median_house_value"], bins=50)
plt.show()