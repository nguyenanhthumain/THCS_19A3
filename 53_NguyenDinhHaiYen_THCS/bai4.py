chuoi = input("nhập danh sách sô nguyên:")
danh_sach = []
so = ""
for i in chuoi + " ":
    if i != " ":
        so += i 
    else:
        if so != "":
            danh_sach.append(int(so))
            so = ""
max1 = max2 = -999999999
for n in danh_sach:
    if n > max1:
        max2 = max1
        max1 = n 
    elif n > max2 and n != max1:
        max2 = n
if max2 == -999999999:
    print("không có giá trị lớn thứ 2 ")
else:
    print("giá trị lớn thứ 2 là :",max2)