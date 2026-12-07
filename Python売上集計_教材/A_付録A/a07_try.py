for text in ["2", "未確定", "3"]:
    try:
        quantity = int(text)
    except ValueError:
        print("入力不備:", text)
        continue
    print(quantity)
