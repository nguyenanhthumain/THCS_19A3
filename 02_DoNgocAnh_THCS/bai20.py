n = int(input("Nhập số cặp key-value: "))

d = {}
for i in range(n):
    key = int(input("Nhập key: "))
    value = int(input("Nhập value: "))
    d[key] = value

ket_qua = {}

for key in d:
    if d[key] > 50:   
        ket_qua[key] = d[key]

print("Dictionary ban đầu:")
print(d)

print("Các cặp key-value có giá trị > 50:")
print(ket_qua)
