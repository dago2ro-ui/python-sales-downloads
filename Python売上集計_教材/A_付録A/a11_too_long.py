import pandas as pd

data = [["ノート", 3000, "余分"], ["ペン", 1000, None]]
table = pd.DataFrame(data, columns=["商品名", "金額"])
