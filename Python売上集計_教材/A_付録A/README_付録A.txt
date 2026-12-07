付録A教材｜学習の進め方

ZIPを展開し専用フォルダーで使用。Thonnyで各.pyを開いてF5。
a03_sales.csvはa03_read_csv.py・a09_attribute.pyと同じフォルダーに置く。
必要な外部ライブラリ（全27本）：
外部ライブラリ不要（16本）：a01_values.py、a02_print.py、a03_read_csv.py、a04_dictionary.py、a05_break.py、a05_continue.py、a05_nested.py、a06_list.py、a06_rows.py、a07_try.py、a07_valueerror.py、a08_comments.py、a09_attribute.py、a09_method.py、a11_check_rows.py、a12_items.py
pandasが必要（8本）：a09_property.py、a11_all_short.py、a11_dataframe.py、a11_missing.py、a11_too_long.py、a12_table.py、a13_groupby.py、a11_empty.py
pandas・openpyxlが必要（3本）：a10_import.py、a14_one_sheet.py、a14_two_sheets.py
導入・復旧は付録B参照。requirements.txtは動作確認環境の再現用。既に利用できる環境を指定版に入れ替える必要はありません。
a07_valueerror.py、a11_all_short.py、a11_too_long.pyは意図的にエラーで終了（最終行はValueError）。
a14の出力は同名練習用.xlsxを上書きする。業務用ファイルとは別フォルダーで実行。
動作確認環境：Python 3.13.5 / pandas 2.2.3 / openpyxl 3.1.5。
