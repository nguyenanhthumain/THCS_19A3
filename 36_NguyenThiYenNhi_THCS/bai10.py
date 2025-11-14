luong_co_ban = float(input("Nhập số lương cơ bản: "))
so_ngay_cong = int(input("Nhập số ngày công: "))
luong_1_ngay = luong_co_ban / 22
if so_ngay_cong > 22:
    thuong = 0.10 * luong_co_ban
    nhan = luong_co_ban*so_ngay_cong + thuong
elif so_ngay_cong < 22:
    phat = 0.05 * luong_co_ban
    nhan = luong_co_ban*so_ngay_cong - phat
print("luong_thuc_nhan:",nhan)