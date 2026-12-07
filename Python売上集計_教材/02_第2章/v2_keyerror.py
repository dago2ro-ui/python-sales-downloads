"""第2章: CSVに「部署」列がない場合のKeyErrorを確認する（任意）。"""
import csv

with open("v2_missing_department.csv", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        # 部署の見出しがないときのエラーを確認する
        print(row["部署"])
