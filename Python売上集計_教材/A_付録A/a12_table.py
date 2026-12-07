import pandas as pd

rows = [("東日本営業部", 8100),
        ("西日本営業部", 7200)]
rows.append(["合計", 15300])
print(pd.DataFrame(rows, columns=["部署", "金額"]).to_string(index=False))
