n = int(input("Nhập số phần tử: "))
a = []
for i in range(n):
    a.append(int(input(f"a[{i}] = ")))
max1 = a[0]
max2 = a[0]
for i in range(1, n):
    if a[i] > max1:
        max2 = max1
        max1 = a[i]
    elif a[i] < max1 and a[i] > max2:
        max2 = a[i]
print("Giá trị lớn thứ hai:", max2)
