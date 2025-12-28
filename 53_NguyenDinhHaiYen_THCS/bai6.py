import csv
with open("nhan_vien.csv","w",newline = "",encoding = "utf-8") as f :
    writer = csv.writer(f)
    writer.writerow(["ID","tên","lương"])
    writer.writerow(["1","linh","3000000"])
    writer.writerow(["2","tuấn","5000000"])
    writer.writerow(["3","long"," 4500000"])
# đọc file bằng DictReader
with open("nhan_vien.csv","r",encoding = "utf-8") as f :
    reader = csv.DictReader(f)
    print("nhân viên có lương trên 4000000:")
    for dong in reader :
        if int(dong["lương"]) > 4000000:
            print("ID:",dong["ID"],"tên:",dong["tên"],"lương",dong["lương"])