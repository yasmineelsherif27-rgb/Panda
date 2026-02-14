import pandas as pd
employees = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'salary': [5000, 6000, 7000]
})

employees['bonus'] = employees['salary'] * 2

print(employees)
