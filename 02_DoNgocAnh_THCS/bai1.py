#Bài 1: Viết chương trình nhập vào một chuỗi và đếm số lượng ký tự chữ cái, chữ số
#và ký tự đặc biệt trong chuỗi đó
s = input("Nhập chuỗi: ")

chu_cai = 0
chu_so = 0
ky_tu_dac_biet = 0

for ch in s:
    ma = ord(ch)
    if (65 <= ma <= 90) or (97 <= ma <= 122):
        chu_cai += 1
    elif 48 <= ma <= 57:
        chu_so += 1
    else:
        ky_tu_dac_biet += 1

print("Số chữ cái:", chu_cai)
print("Số chữ số:", chu_so)
print("Số ký tự đặc biệt:", ky_tu_dac_biet)
