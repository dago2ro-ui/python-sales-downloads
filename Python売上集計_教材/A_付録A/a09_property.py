import pandas as pd

table = pd.DataFrame([["ノート", 3000]],
                     columns=["商品名", "金額"])
print(table.shape)
