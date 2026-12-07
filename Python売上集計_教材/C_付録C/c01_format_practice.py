"""小さな表で、値を変えずに装飾する。"""
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

# 装飾前の練習用ファイルを作る
items = pd.DataFrame([["ノート", 3000], ["ペン", 1000]],
                     columns=["商品名", "金額"])
items.to_excel("装飾練習_前.xlsx", index=False, engine="openpyxl")

# 保存した表を読み込み、表示だけを変更する
book = load_workbook("装飾練習_前.xlsx")
sheet = book.active
sheet.column_dimensions["A"].width = 18
sheet.column_dimensions["B"].width = 14
for cell in sheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="24578D")
for cell in sheet["B"][1:]:
    cell.number_format = "#,##0"
sheet.freeze_panes = "A2"
book.save("装飾練習_後.xlsx")
print("装飾練習_後.xlsx を作成しました")
