tong_keo = 11
so_hoc_sinh = 10
tong_keo = int(input("Nhập tổng số kẹo: "))
so_hoc_sinh = int(input("Nhập số học sinh: "))

keo_con_thua = tong_keo % so_hoc_sinh       
print(f"Mỗi học sinh nhận được: {keo_moi_hoc_sinh} cái kẹo")
print(f"Số kẹo còn thừa: {keo_con_thua} cái kẹo")