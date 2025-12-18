n = int(input("Nhập số cặp key-value: "))

d = {}

i = 0
while i < n:
    key = input("Nhập key: ")
    value = int(input("Nhập value: "))
    d[key] = value
    i = i + 1

keys = list(d)

key_max = keys[0]
gia_tri_max = d[key_max]

i = 1
while i < len(keys):
    if d[keys[i]] > gia_tri_max:
        gia_tri_max = d[keys[i]]
        key_max = keys[i]
    i = i + 1

print("Key có giá trị lớn nhất:", key_max)
print("Giá trị lớn nhất:", gia_tri_max)
