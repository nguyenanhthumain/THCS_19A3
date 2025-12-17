n = int(input("Nhập số phần tử: "))
a = []
for i in range(n):
    a.append(int(input(f"a[{i}] = ")))
k = int(input("Nhập tổng k: "))
print("Các cặp số có tổng bằng", k)
for i in range(n):
    for j in range(i + 1, n):
        if a[i] + a[j] == k:
            print(a[i], a[j])
