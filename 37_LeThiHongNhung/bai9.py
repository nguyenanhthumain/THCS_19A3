n = int(input("Nhập cấp của ma trận vuông: "))

a = []

i = 0
while i < n:
    hang = []
    j = 0
    while j < n:
        x = int(input("Nhập phần tử a[" + str(i) + "][" + str(j) + "]: "))
        hang.append(x)
        j += 1
    a.append(hang)
    i += 1

tong_cheo_phu = 0

i = 0
while i < n:
    j = 0
    while j < n:
        if i + j == n - 1:
            tong_cheo_phu = tong_cheo_phu + a[i][j]
        j += 1
    i += 1

print("Tổng các phần tử trên đường chéo phụ là:", tong_cheo_phu)
