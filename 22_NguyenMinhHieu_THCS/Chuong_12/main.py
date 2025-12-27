import hinh_hoc

canh = 5
ban_kinh = 3

cv_hv = hinh_hoc.chu_vi_hinh_vuong(canh)

cv_ht = hinh_hoc.chu_vi_hinh_tron(ban_kinh)

print(f"Chu vi hình vuông có cạnh bằng {canh} là:{cv_hv}\nChu vi hình tròn có bán kính {ban_kinh} là: {cv_ht}")

from chuoi_utility import dao_nguoc_chuoi
from chuoi_utility import dem_so_tu

chuoi = input("Nhập chuỗi: ")
dem_tu = dem_so_tu(chuoi)
dao_chuoi = dao_nguoc_chuoi(chuoi)

print("Chuỗi sau khi đảo ngược là", dao_chuoi)
print("Chuỗi có số từ là", dem_tu)