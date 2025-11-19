tien_gui = float(input("Nhập số tiền gửi ban đầu: "))
lai_suat = float(input("Nhập lãi suất (%/năm): ")) 
lai_suat = lai_suat / 100
lai_1_thang = tien_gui * lai_suat * (1/12)
lai_2_quy = tien_gui * lai_suat * (6/12)
lai_3_nam = tien_gui * lai_suat * 3
thang = round(lai_1_thang,2)
quy = round(lai_2_quy,2)
nam = round(lai_3_nam,2)
print("Lãi sau 1 tháng:",thang)
print("Lãi sau 6 tháng:",quy)
print("Lãi sau 3 năm:",nam)

