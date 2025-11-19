so_tien_goc = 50000000
lai_suat_nam = 25
so_tien_goc = float(input("Nhập số tiền gốc (VNĐ): "))
lai_suat_nam = float(input("Nhập lãi suất hàng năm (%): ")) / 100

lai_1_thang = so_tien_goc * lai_suat_nam / 12
lai_2_quy = so_tien_goc * lai_suat_nam / 2
lai_3_nam = so_tien_goc * lai_suat_nam * 3

print(f"Lãi sau 1 tháng: {lai_1_thang:.2f} VNĐ")
print(f"Lãi sau 2 quý: {lai_2_quy:.2f} VNĐ")
print(f"Lãi sau 3 năm: {lai_3_nam:.2f} VNĐ")