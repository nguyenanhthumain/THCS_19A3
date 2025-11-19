luong_co_ban=float(input("Nhap luong co ban(vnd):"))
so_ngay_cong=int(input("Nhap so ngay cong thuc te trong thang:"))
ngay_chuan=22
ty_le_thuong=0.10
ty_le_phat=0.05
luong_mot_ngay=luong_co_ban/ngay_chuan
luong_thuc_te=so_ngay_cong*luong_mot_ngay
tien_thuong_phat=0
if so_ngay_cong>ngay_chuan:
    tien_thuong_phat=luong_thuc_te*ty_le_thuong
    trang_thai="Thưởng"
elif so_ngay_cong<ngay_chuan:
    tien_thuong_phat=luong_thuc_te*(- ty_le_phat)
    trang_thai="Phạt"
else:
    tien_thuong_phat=0
    trang_thai="Không thưởng/phạt"
tong_luong_thuc_nhan=luong_thuc_te+tien_thuong_phat
print("====================")
print(f"luong ngay tieu chuan:{round(luong_mot_ngay):,}vnd")
print(f"luong tinh theo ngay cong({so_ngay_cong} ngay):{round(luong_thuc_te):,}vnd")
if trang_thai=="Thưởng":
    print(f"Tien thuong(10%):{round(tien_thuong_phat):,}vnd")
elif trang_thai=="Phạt":
    print(f"Tien phat(5%):{round(abs(tien_thuong_phat)):,}vnd")
else:
    print(f"Khong co thuong hay phat.")
print(f"TONG LUONG NHAN:{round(tong_luong_thuc_nhan):,}vnd")
print("==================")