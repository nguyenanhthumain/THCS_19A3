n = int(input("Nhập số phần tử: "))
a = []
for i in range(n):
    a.append(int(input(f"a[{i}] = ")))
k = int(input("Nhập k: "))
k = k % n
ket_qua = []
for i in range(n):
    if i < k:
        ket_qua.append(a[n - k + i])
    else:
        ket_qua.append(a[i - k])
print("List sau khi dịch phải:")
print(ket_qua)