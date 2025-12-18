chuoi = input("nhập danh sách số nguyên:")
x = int(input("nhập số vị trí di chuyển:"))
danh_sach = []
so = ""
for i in chuoi + " ":
    if i != " ":
        so += i 
    else:
        if so != "":
            danh_sach.append(int(so))
            so = ""

n = len(danh_sach)
x = x % n
ket_qua = [0]*n
for i in range(n):
    new_index = (i + x)% n
    ket_qua[new_index] = danh_sach[i]
print("danh sách sau khi dịch chuyển:",ket_qua)