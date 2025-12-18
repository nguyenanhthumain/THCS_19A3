n = int(input("Nhập số phần tử: "))
ds = []

i = 0
while i < n:
    x = int(input("Nhập phần tử: "))
    ds = ds + [x]
    i = i + 1

k = int(input("Nhập k: "))

# dịch sang phải k lần
lan = 0
while lan < k:
    cuoi = ds[n - 1]

    i = n - 1
    while i > 0:
        ds[i] = ds[i - 1]
        i = i - 1

    ds[0] = cuoi
    lan = lan + 1

print("Danh sách sau khi dịch:")
print(ds)
