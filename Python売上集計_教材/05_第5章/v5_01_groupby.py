"""小さな表を3種類の条件で集計する。"""
import pandas as pd

# 4明細の表を作る
rows = [
    ["東日本営業部", "ノート", 2000],
    ["西日本営業部", "ノート", 1000],
    ["東日本営業部", "ノート", 3000],
    ["東日本営業部", "ペン", 500]
]
sales = pd.DataFrame(rows, columns=["部署", "商品名", "金額（円）"])
print("【集計前】")
print(sales)

# 部署ごとに金額を合計する
groups = sales.groupby("部署", as_index=False)
department = groups["金額（円）"].sum()
print("【部署別】")
print(department)

# 商品ごとに金額を合計する
groups = sales.groupby("商品名", as_index=False)
product = groups["金額（円）"].sum()
print("【商品別】")
print(product)

# 同じ部署と商品をまとめて金額を合計する
groups = sales.groupby(["部署", "商品名"], as_index=False)
detail = groups["金額（円）"].sum()
print("【部署商品別】")
print(detail)
