n = input("Nhập chuỗi: ")
dem = {}
for ch in n:
    if ch in dem:
        dem[ch] += 1
    else:
        dem[ch] = 1
print(dem)
