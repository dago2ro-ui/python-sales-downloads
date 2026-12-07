"""V5b: 確認済みの5つの表をExcelに出力する。"""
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
# 正常明細と不備を表の行として保持する
sales_rows = []
error_rows = []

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
                # 空欄も確認対象だと分かるように表示する
                value = row[column]
                if value == "":
                    value = "（空欄）"
                error_rows.append([filename, reader.line_num, column, value])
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

            # 部署と商品の組み合わせで集計できるよう正常明細を残す
            sales_rows.append([department, product, sales_amount])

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

# 既存の辞書を表に変換し、正常明細の合計を示す
department_rows = list(department_totals.items())
department_rows.append(["合計", total])
department = pd.DataFrame(department_rows, columns=["部署", "正常明細売上（円）"])
product_rows = list(product_totals.items())
product_rows.append(["合計", total])
product = pd.DataFrame(product_rows, columns=["商品名", "正常明細売上（円）"])

# 正常明細を部署と商品の組み合わせで集計する
sales = pd.DataFrame(sales_rows, columns=["部署", "商品名", "正常明細売上（円）"])
groups = sales.groupby(["部署", "商品名"], as_index=False)
detail = groups["正常明細売上（円）"].sum()
# 確認に必要な情報を列に分けて出す
error_table = pd.DataFrame(error_rows, columns=["ファイル名", "CSV行番号", "対象列", "入力値"])

# Excelに出す前に5つの表をシェルで照合する
print("【集計概要】")
print(summary.to_string(index=False))
print("【部署別】")
print(department.to_string(index=False))
print("【商品別】")
print(product.to_string(index=False))
print("【部署商品別】")
print(detail.to_string(index=False))
print("【入力不備一覧】")
print(error_table.to_string(index=False))

# 5つの表を一つのExcelファイルに出力する
# 提出済み報告書は別名で保存してから再実行する
output_file = "売上集計レポート.xlsx"
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="集計概要", index=False)
    department.to_excel(writer, sheet_name="部署別", index=False)
    product.to_excel(writer, sheet_name="商品別", index=False)
    detail.to_excel(writer, sheet_name="部署商品別", index=False)
    error_table.to_excel(writer, sheet_name="入力不備一覧", index=False)
print(f"Excel報告書を作成しました: {output_file}")
