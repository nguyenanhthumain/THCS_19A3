n = int(input("Nhập số phần tử: "))
a = []

i = 0
while i < n:
    x = int(input("Nhập phần tử: "))
    a.append(x)
    i += 1

k = int(input("Nhập giá trị cần tìm: "))

tim_thay = False

i = 0
while i < n - 1:
    j = i + 1
    while j < n:
        if a[i] + a[j] == k:
            print("Cặp số:", a[i], a[j])
            tim_thay = True
        j += 1
    i += 1

if tim_thay == False:
    print("Không có cặp số nào có tổng bằng", k)
