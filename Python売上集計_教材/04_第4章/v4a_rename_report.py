"""V4a: 集計概要をExcelに出力する。"""
import csv
import pandas as pd

# 集計するCSVファイルを指定する
filenames = [
    "sales_2026_10.csv",
    "sales_2026_11.csv"
]

# 全ファイルの累計を保持する
total = 0
department_totals = {}
product_totals = {}
# 入力件数・正常件数・不備一覧を管理する
input_count = 0
normal_count = 0
errors = []

# ファイルごとに明細を読み込む
for filename in filenames:
    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            input_count += 1
            # 失敗した列を特定できるように変換する
            try:
                column = "数量"
                quantity = int(row[column])
                column = "単価"
                unit_price = int(row[column])
            except ValueError:
                # 金額が不明な明細は0円にせず除外する
                message = (
                    f"{filename} {reader.line_num}行目: "
                    f"{column}='{row[column]}' を整数に変換できません"
                )
                errors.append(message)
                continue

            # 変換に成功した明細だけ集計する
            normal_count += 1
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

# 全ファイルの件数と集計結果を表示する
print(f"処理ファイル数: {len(filenames)}")
print(f"入力明細数: {input_count}")
print(f"正常明細数: {normal_count}")
print(f"除外明細数: {len(errors)}")
print("【部署別（正常明細）】")
for department in department_totals:
    print(f"{department}: {department_totals[department]:,}円")
print("【商品別（正常明細）】")
for product in product_totals:
    print(f"{product}: {product_totals[product]:,}円")
print(f"正常明細の売上合計: {total:,}円")
# 担当部署への確認に必要な不備一覧を表示する
print("【確認が必要な明細】")
for message in errors:
    print(message)
print(f"入力不備が{len(errors)}件あります。")

# 入力不備が残っている場合は暫定値として扱う
report_status = "入力不備なし（検査範囲内）"
if errors:
    report_status = "暫定・要確認"

# 集計済みの数値を報告書の表にまとめる
summary_rows = [
    ["対象ファイル", ", ".join(filenames)],
    ["処理ファイル数", len(filenames)],
    ["入力明細数", input_count],
    ["正常明細数", normal_count],
    ["除外明細数", len(errors)],
    ["正常明細の売上合計（円）", total],
    ["報告状態", report_status]
]

summary = pd.DataFrame(
    summary_rows,
    columns=["確認項目", "結果"]
)

# 出力先を指定する。同名の報告書は上書きされるため注意する
output_file = "売上集計概要_練習.xlsx"
summary.to_excel(output_file, sheet_name="集計概要", index=False,
                 engine="openpyxl")
print(f"Excel報告書を作成しました: {output_file}")
