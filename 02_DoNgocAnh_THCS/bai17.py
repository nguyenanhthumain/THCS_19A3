n = int(input("Nhập số cặp key-value: "))

d = {}
for i in range(n):
    key = int(input("Nhập key: "))
    value = int(input("Nhập value: "))
    d[key] = value

keys = list(d)
key_max = keys[0]
gia_tri_max = d[key_max]

for i in range(1, len(keys)):
    if d[keys[i]] > gia_tri_max:
        gia_tri_max = d[keys[i]]
        key_max = keys[i]

print("Key có giá trị lớn nhất là:", key_max)
print("Giá trị lớn nhất là:", gia_tri_max)
