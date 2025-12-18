n = int(input("Nhập số nguyên n: "))
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in range(len(a)):
    for j in range(len(a)):
        if(a[i] + a[j] == n and i != j):
            print("Cặp số là:", a[i], "và", a[j], " Bằng n")