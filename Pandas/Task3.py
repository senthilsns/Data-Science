import pandas as pd

# Task 7
print("******************** Task 7 *******************")

students = {
'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'], 'Marks': [78, 85, 90, 66, 72],
'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

df = pd.DataFrame(students)
print(df)

avg_mark = df.groupby("Subject")["Marks"].mean()
print("Average Marks per subject =\n ", avg_mark)

count_subject = df.groupby("Subject")["Marks"].count()
print("Subject Count = \n",count_subject)

max_marks = df.groupby("Subject")["Marks"].max()
print(max_marks)

# Task 8
print("******************** Task 8 *******************")

df.plot(x='Name', y='Marks', kind='bar')

df.plot(x='Name', y='Marks', kind='bar').get_figure().savefig('bar_plot.png')

df['Marks'].plot(kind='line').get_figure().savefig('line_plot.png')

df['Marks'].plot(kind='hist').get_figure().savefig('Histogram_plot.png')
