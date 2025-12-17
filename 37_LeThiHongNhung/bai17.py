n = int(input("Nhap so cap key-value: "))

d = {}

# Nhap dictionary
for i in range(n):
    key = input()
    value = int(input())
    d[key] = value

# Tim key co gia tri lon nhat
lan_dau = True

for key in d:
    if lan_dau:
        max_key = key
        max_value = d[key]
        lan_dau = False
    else:
        if d[key] > max_value:
            max_value = d[key]
            max_key = key

print("Key co gia tri lon nhat:", max_key)
print("Gia tri lon nhat:", max_value)
