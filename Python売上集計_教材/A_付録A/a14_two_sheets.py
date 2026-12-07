import pandas as pd

summary = pd.DataFrame([["売上合計", 4000]],
                       columns=["項目", "結果"])
items = pd.DataFrame([["ノート", 3000], ["ペン", 1000]],
                     columns=["商品名", "金額"])
with pd.ExcelWriter("a14_2枚.xlsx", engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="集計概要", index=False)
    items.to_excel(writer, sheet_name="商品別", index=False)
print("a14_2枚.xlsx を作成しました")
