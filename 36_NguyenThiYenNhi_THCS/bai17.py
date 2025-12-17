n = int(input("Số cặp key-value: "))
d = {}
for i in range(n):
    key = input("Key: ")
    value = int(input("Value: "))
    d[key] = value
lan_dau = True
for k in d:
    if lan_dau:
        max_key = k
        max_value = d[k]
        lan_dau = False
    else:
        if d[k] > max_value:
            max_value = d[k]
            max_key = k
print("Key có giá trị lớn nhất:", max_key)
