chuoi = input("nhập danh sách số nguyên :")
target = int(input("nhập giá trị tổng cần tìm:"))
danh_sach = []
so = ""
for i in chuoi +"":
    if i != " ":
        so += i 
    else:
        if so != "":
            danh_sach.append(int(so))
            so= ""
for i in range(len(danh_sach)):
    for n in range( i +1,len(danh_sach)):
        if danh_sach[i] + danh_sach[n] == target :
            print("cặp:",danh_sach[i],danh_sach[n])