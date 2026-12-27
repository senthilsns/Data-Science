import pandas as pd

# Task 4
print("******************** Task 4 *******************")

students = {
'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'], 'Marks': [78, 85, 90, 66, 72],
'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

df = pd.DataFrame(students)
print("Data Frame = ",df)

first_three_rows = df.head(3)
print("First three rows :",first_three_rows)

last_two_rows = df.tail(2)
print("Last two rows :",last_two_rows)

print("Shape: ", df.shape)
print("Column: ", list(df.columns))

# Task 5
print("******************** Task 5 *******************")

df_info = df.info()
print("Info: ", df_info)

df_describe = df.describe()
print("Describe:", df_describe)

df_head = df.head()
print("Head: ", df_head)

df_tail = df.tail()
print("Tail: ", df_tail)

sort_student = df.sort_values(by= 'Marks',ascending= False)
print("Sorted by Marks:",sort_student)

stu_reset_index = sort_student.reset_index(drop=True)
print("Reset Index: ", stu_reset_index)



# Task 6
print("******************** Task 6 *******************")

more_than_75 = df[df["Marks"] > 75]
print("Students scored above 75% = \n ",more_than_75)

student_sub = df[df["Subject"] == "Math"]
print("Students Belong subject = \n ",student_sub)

avg_mark = df["Marks"].mean()
print("average mark :",avg_mark)
print("More than avg Marks : \n", df[df["Marks"]> avg_mark])

failed_student = df[df["Marks"] < 70]
print("Failed student: \n",failed_student)