
n = int(input("Nhập số lượng cặp key-value trong dictionary: "))
dict_so = {}
for i in range(n):
    key = int(input(f"Nhập key thứ {i+1}: "))
    value = int(input(f"Nhập value của key {key}: "))
    dict_so[key] = value
dau_tien = True
for key in dict_so:
    if dau_tien:
        max_value = dict_so[key]
        max_key = key
        dau_tien = False
    else:
        if dict_so[key] > max_value:
            max_value = dict_so[key]
            max_key = key
print(f"\nKey có giá trị lớn nhất là {max_key} với giá trị {max_value}")
