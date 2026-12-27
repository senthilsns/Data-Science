import numpy as np

# Task 5
marks = np.array([78, 85, 90, 66, 72, 88, 95, 60]) 

mean = np.mean(marks)
print("Mean:", mean)

median = np.median(marks)
print("Median:",median)

variance = np.var(marks)
print("Variance:",variance)

std = np.std(marks)
print("Standard Deviation:",std)

min = np.min(marks)
max = np.max(marks)
print(f"Minimum = {min} & Maximum = {max}")

rang = np.ptp(marks)
print("Range:",rang)

# Task 6
print("*"*40)

sort_arr = np.sort(marks) 
print("Sort Array:",sort_arr)

a = np.percentile(marks,25)
b = np.percentile(marks,50)
c = np.percentile(marks,75)
print(f"25th Percentile: {a} ,50th percentile: {b}, 75th percentile: {c}")

avg_mark = np.mean(marks)
avg_count = np.sum(marks > avg_mark)

print(f"Average Mark = {avg_mark}")
print(f"Above average Mark = {avg_count}")