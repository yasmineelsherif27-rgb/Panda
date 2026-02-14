import pandas as pd

data = {
    "employee_id": [1, 2, 3, 4, 5],
    "name": ["Alice", "Mike", "Bob", "Mary", "John"],
    "salary": [5000, 6000, 5500, 7000, 6500]
}

df = pd.DataFrame(data)

 
df['bonus'] = df.apply(lambda row: row['salary'] 
                       if (row['employee_id'] % 2 == 1 and not row['name'].startswith('M')) 
                       else 0, axis=1)

df = df.sort_values('employee_id')

print(df)
