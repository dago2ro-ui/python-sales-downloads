"""V3a: 2つのCSVをまとめて集計する。"""
import csv

# 集計するCSVファイルを指定する
filenames = [
    "sales_2026_10.csv",
    "sales_2026_11_clean.csv"
]

# 全ファイルの累計を保持する
total = 0
department_totals = {}
product_totals = {}

# ファイルごとに明細を読み込む
for filename in filenames:
    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # 1件の売上を計算して加算する
            quantity = int(row["数量"])
            unit_price = int(row["単価"])
            sales_amount = quantity * unit_price
            total += sales_amount

            # 部署別に売上を集計する
            department = row["部署"]
            if department not in department_totals:
                department_totals[department] = 0
            department_totals[department] += sales_amount

            # 商品別に売上を集計する
            product = row["商品名"]
            if product not in product_totals:
                product_totals[product] = 0
            product_totals[product] += sales_amount

# 全ファイルの集計結果を表示する
print("【部署別】")
for department in department_totals:
    print(f"{department}: {department_totals[department]:,}円")
print("【商品別】")
for product in product_totals:
    print(f"{product}: {product_totals[product]:,}円")
print(f"売上合計: {total:,}円")
