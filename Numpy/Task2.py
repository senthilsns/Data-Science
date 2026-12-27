import numpy as np

# Task 3
values = np.array([2, 4, 6, 8, 10])

squareRoot =np.sqrt(values)
print("Square root:",squareRoot)

expo = np.exp(values)
print("Exponential:",expo)

log = np.log(values)
print("Natural logarithm:",log)

sum = np.sum(values)
print("sum:",sum)

cum = np.cumsum(values)
print("Cumulative Sum:",cum)

# Task 4
data = np.array([
[10, 20, 30],
[40, 50, 60],
[70, 80, 90]])

print("*" * 40)
row_wise = np.sum(data, axis=1)
print("Row-wise sum:", row_wise)

col_wise = np.sum(data, axis=0)
print("Column-wise sum:", col_wise)

minValue = np.min(data)
print("Minimum Value:", minValue)

maxValue = np.max(data)
print("Maximum Value:",maxValue)

mean = np.mean(data)
print("Overall mean:", mean)
