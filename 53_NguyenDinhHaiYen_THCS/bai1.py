chuoi = input("nhập vào 1 chuỗi :")

dem_chu = 0
dem_so = 0
dem_dac_biet = 0
for i in chuoi :
    if('a'<= i <= ' b') or ( 'A'<= i <= 'B'):
        dem_chu += 1
    elif '0' <= i <= '9':
        dem_so += 1
    else:
        dem_dac_biet += 1
print("Chữ cái:",dem_chu)
print("Chữ số:", dem_so)
print("Kí tự đặc biệt:",dem_dac_biet)