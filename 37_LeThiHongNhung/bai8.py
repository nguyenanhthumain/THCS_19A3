n = int(input("Nhập số phần tử: "))
a = []

i = 0
while i < n:
    x = int(input("Nhập phần tử: "))
    a.append(x)
    i += 1

k = int(input("Nhập k: "))

# chuẩn hóa k
k = k % n

ket_qua = []

# thêm các phần tử từ vị trí n-k đến n-1
i = n - k
while i < n:
    ket_qua.append(a[i])
    i += 1

# thêm các phần tử từ 0 đến n-k-1
i = 0
while i < n - k:
    ket_qua.append(a[i])
    i += 1

print("Danh sách sau khi dịch phải", k, "vị trí:")
print(ket_qua)
