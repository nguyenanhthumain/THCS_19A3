import csv

with open("nhan_vien.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow(["ID", "Tên", "Lương"])
    
    writer.writerow([1, "Binh Minh", 45000])
    writer.writerow([2, "Dang Khôi", 60000])
    writer.writerow([3, "Ngọc Anh", 75000])
    writer.writerow([4, "Kiều Phương", 50000])
    writer.writerow([5, "Đình Dũng", 90000])

with open("nhan_vien.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    print("Danh sách nhân viên có lương trên 50000:")
    for row in reader:
        if int(row["Lương"]) > 50000:
            print(f"ID: {row['ID']}, Tên: {row['Tên']}, Lương: {row['Lương']}")