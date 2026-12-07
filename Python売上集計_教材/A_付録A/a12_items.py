department_totals = {"東日本営業部": 8100,
                     "西日本営業部": 7200}
total = 15300
department_rows = list(department_totals.items())
print(department_rows)
department_rows.append(["合計", total])
print(department_rows)
print(department_totals)
