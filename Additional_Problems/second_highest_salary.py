import pandas as pd

df = pd.DataFrame({
    "id": [1, 2, 3, 4, 5],
    "salary": [3000, 2000, 3000, 1000, 4000]
})

distinct_salaries = df['salary'].drop_duplicates().sort_values(ascending=False).reset_index(drop=True)
 
second_highest = distinct_salaries[1] if len(distinct_salaries) > 1 else None

print(second_highest)
