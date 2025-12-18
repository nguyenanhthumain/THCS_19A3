chuoi = input("nhập danh sách số nguyên :")
danh_sach = []
so = ""
for i in chuoi + " ":
    if i != " ":
        so += i
    else:
        if so != "":
            danh_sach.append(int(so))
            so = ""
ket_qua = []
for n in danh_sach:
    co_trung = False
    for x in ket_qua:
        if n == x :
            co_trung = True
            break
    if not co_trung:
        ket_qua.append(n)
print(" danh sách sau khi loại bỏ trùng lặp :",ket_qua)

