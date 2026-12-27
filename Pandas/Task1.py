import pandas as pd

# Task 1
print("************* TASK 1 *******************")
marks = [78, 85, 90, 66, 72]
stu_mark = pd.Series(marks)
print(stu_mark)

series_val = stu_mark.values
print(f"Series Values: {series_val}")

index_val = stu_mark.index
print(f"Index: {index_val}")

mark_type = stu_mark.dtype
print(f"Data Type: {mark_type}")

first_element = stu_mark.head(1)
print(f"First Value: {first_element}")

last_two_element = stu_mark.tail(2)
print(f"Last two Elements: {last_two_element}")

print("*" * 40)

# Task 2
print("******************** Task 2 *******************")

grace_mark = stu_mark + 5
print("Grace marks: ",grace_mark)

subtract_mark = stu_mark - 2
print("Subtract mark: ", subtract_mark)

multifly_mark = stu_mark * 1.05
print("Multiply mark: ", multifly_mark)

divided_mark = stu_mark / 2
print("Divided mark:",divided_mark)


# Task 3
print("******************** Task 3 *******************")

max_mark = stu_mark.max()
print("Maximum mark : ", max_mark)

min_mark = stu_mark.min()
print("Minimum mark : ", min_mark)

sum_mark = stu_mark.sum()
print("Sum of mark:",sum_mark)

mean_mark = stu_mark.mean()
print("Mean mark:", mean_mark)

pass_status = stu_mark.apply(lambda x: "Pass" if x >= 70  else "Fail")
print("Pass status :" , pass_status)

pass_count = (pass_status == 'Pass').sum()
print("Pass count: ", pass_count)