luong_co_ban = float(input("Nhập mức lương cơ bản: "))
ngay_cong = int(input("Nhập số ngày công trong tháng: "))

# Lương 1 ngày
luong_1_ngay = luong_co_ban / 22

# Lương cơ bản theo ngày công thực tế
luong_thang = luong_1_ngay * ngay_cong

# Tính thưởng hoặc phạt
if ngay_cong > 22:
    thuong = luong_thang * 0.10
    phat = 0
elif ngay_cong < 22:
    phat = luong_thang * 0.05
    thuong = 0
else:  # bằng 22 ngày → không thưởng, không phạt
    thuong = 0
    phat = 0

# Tổng lương thực nhận
tong_luong = luong_thang + thuong - phat

print("Lương thực nhận:", tong_luong)
