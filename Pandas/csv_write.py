import pandas  as pd

n = int(input('Enter the number of records: '))
namelst,agelst,markslst =[],[],[]

for i in range(0,n):
    name = input('Enter the Name: ')
    namelst.append(name)
    age = int(input('Enter the Age: '))
    agelst.append(age)
    marks = int(input('Enter the Marks: '))
    markslst.append(marks)

stu_data = {
    'name': namelst,
    'age': agelst,
    'mark': markslst
}

print(stu_data)

df = pd.DataFrame(stu_data)
print(df)
df.to_csv('students.csv',mode='a', index=False, header= False)
