# 整数に変換できない数量は表示せず、次の値へ進む
for text in ["2", "未確定", "3"]:
    try:
        quantity = int(text)
    except ValueError:
        continue
    print(quantity)
