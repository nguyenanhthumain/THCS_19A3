import csv
with open('Chuong 13/nhan_vien.csv', 'r', encoding='utf-8') as oidoioi:
    dulieu = csv.reader(oidoioi)
    next(dulieu)
    for row in dulieu:
        if(int(row[2]) > 50000):
            print(row[0], row[1], row[2])