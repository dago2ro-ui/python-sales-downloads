"""V1: CSVから売上合計を求める。"""
import csv

# 売上全体の合計を0円から始める
total = 0

# 売上CSVを開いて見出し名で読み込む
with open("sales_2026_10.csv", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    # 1明細ずつ売上を計算して合計に足す
    for row in reader:
        quantity = int(row["数量"])
        unit_price = int(row["単価"])
        sales_amount = quantity * unit_price
        total += sales_amount

# 全明細の処理後に売上合計を表示する
print(f"売上合計: {total:,}円")
