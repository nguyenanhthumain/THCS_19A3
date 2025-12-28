with open("san_pham.txt", "w", encoding="utf-8") as f:
    f.write("ID, Tên sản phẩm, Giá\n")
    f.write("1, Laptop, 1200\n")
    f.write("2, Chuột máy tính, 25\n")
    f.write("3, Bàn phím, 75\n")

id_can_cap_nhat = input("Nhập ID sản phẩm cần cập nhật giá: ")
gia_moi = input("Nhập giá mới: ")

danh_sach_moi = []

with open("san_pham.txt", "r", encoding="utf-8") as f:
    for dong in f:
        dong = dong.strip()

        if dong.startswith("ID"):
            danh_sach_moi.append(dong)
            continue

        parts = dong.split(", ")

        if parts[0] == id_can_cap_nhat:
            dong_moi = f"{parts[0]}, {parts[1]}, {gia_moi}"
            danh_sach_moi.append(dong_moi)
        else:
            danh_sach_moi.append(dong)

with open("san_pham.txt", "w", encoding="utf-8") as f:
    for dong in danh_sach_moi:
        f.write(dong + "\n")