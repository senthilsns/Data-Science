import pandas as pd

student_data = {
    'name': ['senthil','kumar','venkat'],
     'Age': [10,20,30],
     'marks': [99,98,97]
}

teacher_data = {
    'name': ['venkat','reshmi','kumar'],
    'salary':[10000,15000,45000],
    'skills':['ios','genai','agentic ai']
}

df1 = pd.DataFrame(student_data)
df2 = pd.DataFrame(teacher_data)

with pd.ExcelWriter('SchoolData.xlsx',mode = 'a', if_sheet_exists= 'overlay') as writer:
    student_row = writer.sheets['Students'].max_row
    teacher_row = writer.sheets['Teachers'].max_row

    df1.to_excel(writer, sheet_name='Students', startrow=student_row,header= False,index= False)
    df2.to_excel(writer, sheet_name='Teachers',startrow= teacher_row, header= False,index= False)

print('Excel created')