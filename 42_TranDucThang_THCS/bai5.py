# Bài 5
tien_goc = float(input("Nhập số tiền gửi ban đầu (VNĐ): "))
lai_suat_nam = float(input("Nhập lãi suất hàng năm (ví dụ 0.06 cho 6% nhớ là phải nhập hẹ): "))

lai_1_thang = tien_goc * lai_suat_nam * (1/12)
lai_2_quy = tien_goc * lai_suat_nam * 0.5
lai_3_nam = tien_goc * lai_suat_nam * 3

print(f"Lãi sau 1 tháng: {lai_1_thang:.2f} VNĐ")
print(f"Lãi sau 2 quý (6 tháng): {lai_2_quy:.2f} VNĐ")
print(f"Lãi sau 3 năm: {lai_3_nam:.2f} VNĐ")