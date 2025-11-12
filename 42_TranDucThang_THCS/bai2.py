# Bài 2

tong_keo = int(input("Nhập tổng số kẹo: "))
so_hoc_sinh = int(input("Nhập số học sinh: "))

keo_moi_hs = tong_keo // so_hoc_sinh
keo_con_thua = tong_keo % so_hoc_sinh

print("Mỗi học sinh nhận được:", keo_moi_hs, "kẹo")
print("Số kẹo còn thừa:", keo_con_thua, "cái")