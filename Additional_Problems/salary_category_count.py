import pandas as pd

df = pd.DataFrame({
    "account_id": [1, 2, 3, 4, 5, 6],
    "income": [15000, 25000, 60000, 18000, 50000, 70000]
})

salary_counts = {
    "Low Salary": ((df['income'] < 20000).sum()),
    "Average Salary": ((df['income'] >= 20000) & (df['income'] <= 50000)).sum(),
    "High Salary": ((df['income'] > 50000).sum())
}

result = pd.DataFrame(list(salary_counts.items()), columns=['salary_category', 'account_count'])

print(result)
