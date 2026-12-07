import csv

with open("a03_sales.csv", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(reader.line_num, row["商品名"])
