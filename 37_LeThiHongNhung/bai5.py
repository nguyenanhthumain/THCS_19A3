n = int(input("Nhập số phần tử: "))
a = []

i = 0
while i < n:
    x = int(input("Nhập phần tử: "))
    a.append(x)
    i += 1

ket_qua = []

i = 0
while i < n:
    da_ton_tai = False
    j = 0
    while j < len(ket_qua):
        if a[i] == ket_qua[j]:
            da_ton_tai = True
            break
        j += 1

    if da_ton_tai == False:
        ket_qua.append(a[i])

    i += 1

print("Danh sách sau khi loại bỏ trùng lặp:")
print(ket_qua)
