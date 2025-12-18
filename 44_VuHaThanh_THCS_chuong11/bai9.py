n = int(input("Nhập kích thước ma trận vuông: "))

tong = 0
for i in range(n):
    for j in range(n):
        x = int(input(f"Nhập phần tử a[{i}][{j}]: "))
        if j == n - 1 - i:   
            tong += x

print("Tổng các phần tử trên đường chéo phụ:", tong)