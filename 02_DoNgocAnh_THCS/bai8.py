n = int(input("Nhập số phần tử: "))

a = []
for i in range(n):
    x = int(input())
    a = a + [x]   

k = int(input("Nhập k: "))

k = k % n  

ket_qua = []

for i in range(n):
    ket_qua = ket_qua + [a[i - k]]   

print("Danh sách sau khi dịch phải", k, "vị trí:")
print(ket_qua)