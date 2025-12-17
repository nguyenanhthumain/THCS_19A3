n = int(input("Nhập số phần tử: "))
a = []

i = 0
while i < n:
    x = int(input("Nhập phần tử: "))
    a.append(x)
    i += 1

lon_nhat = a[0]
lon_thu_hai = None

i = 1
while i < n:
    if a[i] > lon_nhat:
        lon_thu_hai = lon_nhat
        lon_nhat = a[i]
    elif a[i] < lon_nhat:
        if lon_thu_hai is None or a[i] > lon_thu_hai:
            lon_thu_hai = a[i]
    i += 1

if lon_thu_hai is None:
    print("Không tồn tại giá trị lớn thứ hai")
else:
    print("Giá trị lớn thứ hai là:", lon_thu_hai)
