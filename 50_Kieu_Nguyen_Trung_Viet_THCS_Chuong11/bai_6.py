n = int(input("Nhập số phần tử: "))
ds = []

i = 0
while i < n:
    x = int(input("Nhập số: "))
    ds = ds + [x]
    i = i + 1

tong_chan = 0
tong_le = 0

i = 0
while i < n:
    if ds[i] % 2 == 0:
        tong_chan = tong_chan + ds[i]
    else:
        tong_le = tong_le + ds[i]
    i = i + 1

print("Tổng các số chẵn:", tong_chan)
print("Tổng các số lẻ:", tong_le)
