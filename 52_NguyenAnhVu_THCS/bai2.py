tong_so_keo = int(input("Nhập tổng số kẹo: "))
so_hoc_sinh = int(input("Nhập số học sinh: "))
keo_hocsinh= tong_so_keo // so_hoc_sinh
keo_thua= tong_so_keo % so_hoc_sinh
print("Mỗi học sinh được nhận:", keo_hocsinh, "kẹo")
print("Số kẹo thừa:", keo_thua, "kẹo")