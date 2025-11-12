so_tien_ban_dau =float(input("Nhập số tiền ban đầu: "))
lai_suat_nam = float(input("Nhập lãi suất năm (theo %): "))
lai_1thang = so_tien_ban_dau * lai_suat_nam * 1/12
lai_2quy = so_tien_ban_dau * lai_suat_nam * 6/12
lai_3nam = so_tien_ban_dau * lai_suat_nam * 3
print ("Lãi suất sau 1 tháng là:", lai_1thang)
print ("Lãi suất sau 2 quý là:", lai_2quy)
print ("Lãi suất sau 3 năm là:", lai_3nam)