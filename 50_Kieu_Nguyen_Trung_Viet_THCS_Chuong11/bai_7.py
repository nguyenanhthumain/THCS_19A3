n = int(input("Nhập số phần tử: "))
ds = []

i = 0
while i < n:
    x = int(input("Nhập số: "))
    ds = ds + [x]
    i = i + 1

S = int(input("Nhập tổng cần tìm: "))

i = 0
while i < n:
    j = i + 1
    while j < n:
        if ds[i] + ds[j] == S:
            print("Cặp số:", ds[i], ds[j])
        j = j + 1
    i = i + 1
