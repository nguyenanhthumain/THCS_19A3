a = [0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 0, 0, 0, 0, 0]
k = int(input("Nhập số nguyên k: "))
for i in a:
    if(i != 0):
        a[i - k] = a[i]
for i in range(k):
    a.append(0)
for i in range(len(a)):
    print(a[i], end=" ")