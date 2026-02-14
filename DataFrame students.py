import pandas as pd
students = pd.DataFrame({
    'student_id': [100, 101, 102],
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [20, 21, 22]
})

result = students.loc[students['student_id'] == 101, ['name', 'age']]

print(result)
