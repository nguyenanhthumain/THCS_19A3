a = input("Nhập chuỗi: ")
chu_cai = 0
chu_so = 0
dac_biet = 0
for i in a:
    if ('a' <= i <= 'z') or ('A' <= i <= 'Z'):
        chu_cai += 1
    elif '0' <= i <= '9':
        chu_so += 1
    else:
        dac_biet += 1
print("Số chữ cái:", chu_cai)
print("Số chữ số:", chu_so)
print("Số ký tự đặc biệt:", dac_biet)