"""V5bの報告書を別名で保存し、表示だけを整える。"""
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from unicodedata import east_asian_width

# 第5章で保存・照合した報告書を読み込む
source = "売上集計レポート.xlsx"
output = "売上集計レポート_装飾済み.xlsx"
book = load_workbook(source)
expected = ["集計概要", "部署別", "商品別",
            "部署商品別", "入力不備一覧"]
if book.sheetnames != expected:
    raise ValueError("第5章の5シート構成を確認してください")

# 全シートの見出しを装飾し、金額の表示を整える
for sheet in book.worksheets:
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="24578D")
    sheet.freeze_panes = "A2"
    for column in sheet.columns:
        if column[0].value == "正常明細売上（円）":
            for cell in column[1:]:
                cell.number_format = "#,##0"

# 集計概要の金額だけを3桁区切りにする
for row in book["集計概要"].iter_rows(min_row=2):
    if row[0].value == "正常明細の売上合計（円）":
        row[1].number_format = "#,##0"

# 本編の合計行は部署別・商品別の末尾にある
for name in ["部署別", "商品別"]:
    sheet = book[name]
    for cell in sheet[sheet.max_row]:
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor="DCEAF6")

# 表示する文字の長さから列幅を見積もる
for sheet in book.worksheets:
    for column in sheet.columns:
        width = 0
        for cell in column:
            text = "" if cell.value is None else str(cell.value)
            if cell.number_format == "#,##0" and isinstance(cell.value, int):
                text = f"{cell.value:,}"
            length = 0
            for char in text:
                if east_asian_width(char) in ("W", "F"):
                    length += 2
                else:
                    length += 1
            width = max(width, length)
        letter = column[0].column_letter
        sheet.column_dimensions[letter].width = min(60, max(12, width + 4))

# 元のファイルではなく、装飾専用の別名で保存する
book.save(output)
print(f"装飾済み報告書を作成しました: {output}")
