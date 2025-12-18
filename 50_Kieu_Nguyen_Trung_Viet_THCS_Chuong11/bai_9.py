n = int(input("Nhập kích thước ma trận n: "))

a = []
i = 0
while i < n:
    dong = []
    j = 0
    while j < n:
        x = int(input("Nhập phần tử: "))
        dong = dong + [x]
        j = j + 1
    a = a + [dong]
    i = i + 1

tong = 0

i = 0
while i < n:
    j = 0
    while j < n:
        if i + j == n - 1:
            tong = tong + a[i][j]
        j = j + 1
    i = i + 1

print("Tổng các phần tử trên đường chéo phụ là:", tong)
