tien_goc=float(input("Nhap so tien gui ban dau(vnd):"))
lai_suat_nam=float(input("Nhap lai suat hang nam(%):"))/100
lai_1_thang=tien_goc*lai_suat_nam*(1/12)
lai_2_quy=tien_goc*lai_suat_nam*(2/4)
lai_3_nam=tien_goc*lai_suat_nam*3
print("Ket qua lai don")
print(f"Tien lai sau 1 thang:{round(lai_1_thang):,}vnd")
print(f"Tien lai sau 2 quy(6 thang):{round(lai_2_quy):,}vnd")
print(f"Tien lai sau 3 nam:{round(lai_3_nam):,}vnd")
