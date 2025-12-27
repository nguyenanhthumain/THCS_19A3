import csv

nhan_vien = [
    ["ID", "Tên", "Lương"],
    [1, "NMH", 51000],
    [2, "NTL", 35000],
    [3, "NKP", 20000],
    [4, "NTT", 55000],
    [5, "TVG", 52000]
]

with open('nhan_vien.csv', 'w', encoding='utf-8') as file:
    write = csv.writer(file)
    write.writerows(nhan_vien)

with open('nhan_vien.csv', 'r', encoding='utf-8') as file:
    read = csv.DictReader(file)
    for i in read:
        print(i["ID"], i["Tên"], i["Lương"])

print("Ds những người có mức lương trên 50000 là:")
with open('nhan_vien.csv', 'r', encoding='utf-8') as file:        
    readd = csv.DictReader(file)
    for i in readd:
        if(int(i["Lương"]) > 50000):
            print(i["ID"], i["Tên"], i["Lương"])
