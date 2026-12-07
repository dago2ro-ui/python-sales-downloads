"""2つの小さな表を同じExcelファイルに保存する。"""
import pandas as pd

# 2つの表を作る
items = pd.DataFrame(
    [["ノート", 3000], ["ペン", 1000]],
    columns=["商品名", "金額"]
)
summary = pd.DataFrame(
    [["売上合計", 4000]],
    columns=["確認項目", "結果"]
)

# 1つのファイルに2つのシートを書き込む
with pd.ExcelWriter("複数シート練習.xlsx", engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="集計概要", index=False)
    items.to_excel(writer, sheet_name="商品別", index=False)
print("複数シート練習.xlsx を作成しました")
