import csv

bang_gia = [
    ["ID", "Tên sản phẩm", "Giá"],
    [1, "Laptop", 1200],
    [2, "Chuột máy tính", 25],
    [3, "Bàn phím", 75]
]

with open('san_pham.txt', 'w', encoding = 'utf-8') as file:
    write = csv.writer(file)
    write.writerows(bang_gia)

id_need_to_update = int(input("Nhập ID cần cập nhật: "))
new_price = int(input("Nhập giá mới(nghìn vnd): "))

bang_gia_moi = []
if((id_need_to_update < 4) and (id_need_to_update > 0)):
    with open('san_pham.txt', 'r', encoding = 'utf-8') as file:
        read = csv.reader(file)
        for i in read:
            if(not i):
                continue
            if(i[0] == "ID"):
                bang_gia_moi.append(i)
            else:
                if(int(i[0]) == id_need_to_update):
                    i[2] = str(new_price)
                    print("Đã sửa giá thành công!")
                bang_gia_moi.append(i)

else:
    print(f"không tìm thấy ID sản phẩm '{id_need_to_update}'")

with open('san_pham.txt', 'w', encoding = 'utf-8') as file:
    write = csv.writer(file)
    write.writerows(bang_gia_moi)