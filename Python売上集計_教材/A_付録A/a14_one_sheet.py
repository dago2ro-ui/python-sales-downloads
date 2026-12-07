import pandas as pd

items = pd.DataFrame([["ノート", 3000], ["ペン", 1000]],
                     columns=["商品名", "金額"])
items.to_excel("a14_1枚.xlsx", sheet_name="商品別",
               index=False, engine="openpyxl")
print("a14_1枚.xlsx を作成しました")
