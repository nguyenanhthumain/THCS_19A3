m = int(input("Nhập số hàng: "))
n = int(input("Nhập số cột: "))

a = []

i = 0
while i < m:
    hang = []
    j = 0
    while j < n:
        x = int(input("Nhập a[" + str(i) + "][" + str(j) + "]: "))
        hang.append(x)
        j += 1
    a.append(hang)
    i += 1

# tính tổng hàng đầu tiên
tong_lon_nhat = 0
j = 0
while j < n:
    tong_lon_nhat = tong_lon_nhat + a[0][j]
    j += 1

chi_so_hang = 0

i = 1
while i < m:
    tong_hang = 0
    j = 0
    while j < n:
        tong_hang = tong_hang + a[i][j]
        j += 1

    if tong_hang > tong_lon_nhat:
        tong_lon_nhat = tong_hang
        chi_so_hang = i

    i += 1

print("Hàng có tổng lớn nhất là hàng:", chi_so_hang)
print("Tổng lớn nhất:", tong_lon_nhat)
print("Các phần tử của hàng đó:")

j = 0
while j < n:
    print(a[chi_so_hang][j], end=" ")
    j += 1
