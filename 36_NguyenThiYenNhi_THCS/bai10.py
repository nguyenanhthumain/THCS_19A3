s = int(input("Nhập số hàng: "))
n = int(input("Nhập số cột: "))
a = []
for i in range(s):
    row = []
    for j in range(n):
        row.append(int(input(f"a[{i}][{j}] = ")))
    a.append(row)
max_tong = None
hang_max = 0
for i in range(s):
    tong = 0
    for j in range(n):
        tong += a[i][j]
    if max_tong is None or tong > max_tong:
        max_tong = tong
        hang_max = i
print("Hàng có tổng lớn nhất:", hang_max)
print("Tổng =", max_tong)
