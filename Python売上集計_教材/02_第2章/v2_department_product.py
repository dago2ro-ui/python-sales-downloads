"""V2b: CSVを部署別・商品別に集計する。"""
import csv

# 売上全体の合計を0円から始める
total = 0
# 部署ごとの合計を記録する辞書
department_totals = {}
# 商品ごとの合計を記録する辞書
product_totals = {}

# 売上CSVを開いて見出し名で読み込む
with open("sales_2026_10_v2.csv", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    # 1明細ずつ売上を計算して合計に足す
    for row in reader:
        quantity = int(row["数量"])
        unit_price = int(row["単価"])
        sales_amount = quantity * unit_price
        total += sales_amount

        # 初登場の部署だけ0円で登録して加算する
        department = row["部署"]
        if department not in department_totals:
            department_totals[department] = 0
        department_totals[department] += sales_amount

        # 初登場の商品だけ0円で登録して加算する
        product = row["商品名"]
        if product not in product_totals:
            product_totals[product] = 0
        product_totals[product] += sales_amount

# 全明細の処理後に部署別の内訳を表示する
print("【部署別】")
for department in department_totals:
    print(f"{department}: {department_totals[department]:,}円")
# 商品別の内訳を表示する
print("【商品別】")
for product in product_totals:
    print(f"{product}: {product_totals[product]:,}円")
# 全明細の処理後に売上合計を表示する
print(f"売上合計: {total:,}円")
