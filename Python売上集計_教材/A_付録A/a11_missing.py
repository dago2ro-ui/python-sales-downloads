import pandas as pd

data = [["ノート", 3000], ["ペン"]]
table = pd.DataFrame(data, columns=["商品名", "金額"])
print(table.to_string(index=False))
