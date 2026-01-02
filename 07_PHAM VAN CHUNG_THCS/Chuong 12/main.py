import hinhhoc
from chuoi_utility import dao_nguoc_chuoi, dem_so_tu
canh = 5
ban_kinh = 3
cv_hinh_vuong = hinhhoc.chu_vi_hinh_vuong(canh)
cv_hinh_tron = hinhhoc.chu_vi_hinh_tron(ban_kinh)
print(f"Chu vi hình vuông với cạnh {canh} là: {cv_hinh_vuong}")
print(f"Chu vi hình tròn với bán kính {ban_kinh} là: {cv_hinh_tron}")
a = "oidoioi toi la chung"
print("Chuỗi đảo ngược của 'oidoioi' là:", dao_nguoc_chuoi(a))
print("Số từ trong chuỗi 'oidoioi' là:", dem_so_tu(a))