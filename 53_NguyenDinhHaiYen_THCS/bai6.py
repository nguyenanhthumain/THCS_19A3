chuoi = input("nhập danh sách số nguyên :")
danh_sach = []
so = ""
for i in chuoi +" ":
    if i != " ":
        so += i
    else:
        if so != "":
            danh_sach.append(int(so))
            so = ""
tong_chan = 0 
tong_le = 0
for x in danh_sach:
    if x % 2 == 0 :
        tong_chan += x 
    else:
        tong_le += x
print("tổng số chẵn :",tong_chan)
print("tổng số lẻ :",tong_le)

