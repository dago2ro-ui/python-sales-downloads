import pandas as pd

rows = [["ノート", 3000], ["ペン", 1000]]
by_rows = pd.DataFrame(rows, columns=["商品名", "金額"])
by_cols = pd.DataFrame({"商品名": ["ノート", "ペン"],
                        "金額": [3000, 1000]})
print(by_rows.to_string(index=False))
print(by_cols.to_string(index=False))
