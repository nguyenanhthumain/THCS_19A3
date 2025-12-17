s = input("Nhập chuỗi: ")

chu_cai = 0
chu_so = 0
dac_biet = 0

for ch in s:
    # kiểm tra chữ cái
    if ('A' <= ch <= 'Z') or ('a' <= ch <= 'z'):
        chu_cai += 1
    # kiểm tra chữ số
    elif '0' <= ch <= '9':
        chu_so += 1
    # còn lại là ký tự đặc biệt
    else:
        dac_biet += 1

print("Số chữ cái:", chu_cai)
print("Số chữ số:", chu_so)
print("Số ký tự đặc biệt:", dac_biet)