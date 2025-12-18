n = int(input("Nhập số phần tử: "))

ds = []
i = 0
while i < n:
    x = int(input("Nhập số: "))
    ds = ds + [x]
    i = i + 1

lon_nhat = ds[0]
lon_thu_hai = ds[0]

i = 1
while i < n:
    if ds[i] > lon_nhat:
        lon_thu_hai = lon_nhat
        lon_nhat = ds[i]
    else:
        if ds[i] < lon_nhat:
            lon_thu_hai = ds[i]
    i = i + 1

print("Số lớn thứ hai là:", lon_thu_hai)
