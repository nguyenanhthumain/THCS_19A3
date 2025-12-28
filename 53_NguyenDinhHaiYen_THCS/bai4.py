#1.tạo file san_pham.txt
with open("san_pham.txt","w",encoding = "utf-8") as f :
    f.write("ID,tên sản phẩm,giá\n")
    f.write("1,laptop,1200\n")
    f.write("2,chuột máy tính,25\n")
    f.write("3,bàn phím,75\n")
#2 nhập ID và giá mới 
id_can_sua = input("Nhập ID sản phẩm cần cập nhật: ")
gia_moi = input("Nhập giá mới: ")

#3 Đọc file
with open("san_pham.txt", "r", encoding="utf-8") as f:
    cac_dong = f.readlines()

danh_sach_moi = []

#4 Duyệt từng dòng
for dong in cac_dong:
    dong = dong.strip()

    if dong == "ID, Tên sản phẩm, Giá":
        danh_sach_moi.append(dong + "\n")
        continue

    phan = dong.split(", ")

    if phan[0] == id_can_sua:
        dong_moi = phan[0] + ", " + phan[1] + ", " + gia_moi + "\n"
        danh_sach_moi.append(dong_moi)
    else:
        danh_sach_moi.append(dong + "\n")

#5 ghi đè
with open("san_pham.txt", "w", encoding="utf-8") as f:
    for dong in danh_sach_moi:
        f.write(dong)

print("Đã cập nhật giá sản phẩm thành công.")
