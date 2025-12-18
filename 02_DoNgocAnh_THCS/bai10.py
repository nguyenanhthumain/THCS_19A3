
n = int(input("Nhập số hàng: "))
m = int(input("Nhập số cột: "))

ma_tran = []
for i in range(n):
    dong = []
    for j in range(m):
        x = int(input(f"Nhập phần tử a[{i}][{j}]: "))
        dong = dong + [x]   
    ma_tran = ma_tran + [dong]

tong_max = None
hang_max = 0

for i in range(n):
    tong = 0
    for j in range(m):
        tong += ma_tran[i][j]
    if (tong_max is None) or (tong > tong_max):
        tong_max = tong
        hang_max = i

print("Hàng có tổng lớn nhất là hàng", hang_max, "với tổng =", tong_max)
print("Các phần tử của hàng đó:", ma_tran[hang_max])
