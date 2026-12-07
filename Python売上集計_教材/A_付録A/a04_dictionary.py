department_totals = {}
department = "東日本営業部"
if department not in department_totals:
    department_totals[department] = 0
department_totals[department] += 2000
print(department_totals[department])

if department not in department_totals:
    department_totals[department] = 0
department_totals[department] += 3000
print(department_totals[department])
