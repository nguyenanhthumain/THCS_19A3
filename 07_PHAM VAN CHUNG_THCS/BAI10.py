n = float(input("Nhập Lương Của Bạn : "))
a = float(input("Nhập Số Lượng Ngày Công : "))
kq = (a - 22)/1 > 0
luong = n / 22
thuong = (luong * a) * 0.1
phat = (luong * a) * 0.05
print("|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|")
print("Nhận Diện : ", kq, "| Diện Đặc Biệt ==> ", a == 22, " <==")
print("=> True - Số Tiền Lương Của Bạn : ", (luong * a) + thuong)
print("=> False - Số Tiền Lương Của Bạn : ", (luong * a) - phat)
print("===> Diện Đặc Biệt : ", (luong * a))