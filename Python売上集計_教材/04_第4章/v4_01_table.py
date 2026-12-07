"""行ごとのリストから小さな表を作る。"""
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
