luong_co_ban = 50000000
so_ngay_cong = 25
luong_co_ban = float(input("Nhập lương cơ bản (VNĐ): "))
so_ngay_cong = int(input("Nhập số ngày công trong tháng: "))

luong_mot_ngay = luong_co_ban / 22
luong_thuc_te = luong_mot_ngay * so_ngay_cong

# Thưởng & phạt
if so_ngay_cong > 22:
    thuong = luong_thuc_te * 0.10
    phat = 0
elif so_ngay_cong < 22:
    thuong = 0
    phat = luong_thuc_te * 0.05
else:
    thuong = 0
    phat = 0

tong_luong = luong_thuc_te + thuong - phat
print(f"Tổng lương thực nhận: {tong_luong:.0f} VNĐ")