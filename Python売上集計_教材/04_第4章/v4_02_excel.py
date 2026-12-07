"""小さな表をExcelに保存する。"""
import pandas as pd

# 1行分の値をリストにまとめる
data = [
    ["ノート", 3000],
    ["ペン", 1000]
]

# 列見出しを指定して表を作る
table = pd.DataFrame(
    data,
    columns=["商品名", "売上金額"]
)
print(table)

# 表をExcelファイルに保存する
table.to_excel("練習.xlsx", index=False, engine="openpyxl")
print("練習.xlsx を作成しました")
