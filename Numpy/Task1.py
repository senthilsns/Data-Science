import numpy as np

# Task 1

array_1d = np.arange(1,11)
print(array_1d)

array_2d = np.arange(1,10).reshape(3,3)
print(array_2d)

listArr = np.array([10,20,30,40,50])
print(listArr)

#shape 
print(array_1d.shape)
print(array_2d.shape)
print(listArr.shape)

print(array_1d.dtype)
print(array_2d.dtype)
print(listArr.dtype)

print("*" * 35)

# Task 2

A = np.array([10, 20, 30, 40])
B = np.array([1, 2, 3, 4]) 

addition = A + B
print("Addition(A+B): ",addition)

subtraction =  A - B
print("Subtraction (A-B): ", subtraction)

multiplication = A * B
print("Multiplication (A*B):", multiplication)

division = A / B
print("Division (A/B):", division)

power = (A ** 2)
print("Power (A**2):", power)