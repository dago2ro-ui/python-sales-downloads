import pandas as pd

rows = [["東日本営業部", "ノート", 2000],
        ["西日本営業部", "ノート", 1000],
        ["東日本営業部", "ノート", 3000],
        ["東日本営業部", "ペン", 500]]
sales = pd.DataFrame(rows, columns=["部署", "商品名", "金額"])
groups = sales.groupby("部署", as_index=False)
by_department = groups["金額"].sum()
print(by_department.to_string(index=False))
groups = sales.groupby("商品名", as_index=False)
by_product = groups["金額"].sum()
print(by_product.to_string(index=False))
groups = sales.groupby(["部署", "商品名"], as_index=False)
detail = groups["金額"].sum()
print(detail.to_string(index=False))
