chuoi = input("Nhập một chuỗi : ")

so_chu_cai = 0
so_chu_so = 0
so_ky_tu_dac_biet = 0

for ky_tu in chuoi :
    if ('a' <= ky_tu <= 'z') or ('A' <= ky_tu <= 'Z') :
        so_chu_cai += 1
    elif '0' <= ky_tu <= '9' :
        so_chu_so += 1 
    else :
        so_ky_tu_dac_biet += 1

print("Số chữ cái là : ", so_chu_cai) 
print("Số chữ số là : ", so_chu_so) 
print("Số ký tự đặc biệt là : ", so_ky_tu_dac_biet) 
