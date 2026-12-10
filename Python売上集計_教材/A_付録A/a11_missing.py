import pandas as pd

data = [["ノート", 3000], ["ペン", None]]
table = pd.DataFrame(data, columns=["商品名", "金額"])
print(table.to_string(index=False))
