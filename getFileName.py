import os
import csv

# 取得したいファイル名のある場所
path = 'C:\Users\user'

# csvを作成したい場所
csvPath = r'C:\list.csv'

# ファイル名を取得
fileList = os.listdir(path)

# 保存先としてcsvPathを指定
with open(csvPath, mode='w', newline='', encoding='UTF-8') as file:
    writer = csv.writer(file)
    # 1件ずつリストに入れて書き込む
    for fileName in fileList:
        writer.writerow([fileName])

print(fileList)