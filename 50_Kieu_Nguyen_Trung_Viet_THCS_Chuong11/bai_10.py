m = int(input("Nhập số dòng: "))
n = int(input("Nhập số cột: "))

a = []
i = 0
while i < m:
    dong = []
    j = 0
    while j < n:
        x = int(input("Nhập phần tử: "))
        dong = dong + [x]
        j = j + 1
    a = a + [dong]
    i = i + 1

hang_max = 0
tong_max = 0

i = 0
while i < m:
    tong = 0
    j = 0
    while j < n:
        tong = tong + a[i][j]
        j = j + 1

    if i == 0 or tong > tong_max:
        tong_max = tong
        hang_max = i

    i = i + 1

print("Hàng có tổng lớn nhất là hàng:", hang_max)
print("Tổng lớn nhất là:", tong_max)
