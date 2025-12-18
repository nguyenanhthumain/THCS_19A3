n = int(input("Nhập số phần tử: "))
ds = []

i = 0
while i < n:
    x = int(input("Nhập phần tử: "))
    ds = ds + [x]
    i = i + 1

ket_qua = []

i = 0
while i < n:
    ton_tai = False

    j = 0
    while j < len(ket_qua):
        if ds[i] == ket_qua[j]:
            ton_tai = True
        j = j + 1

    if ton_tai == False:
        ket_qua = ket_qua + [ds[i]]

    i = i + 1

print("Danh sách sau khi loại bỏ trùng lặp:")
print(ket_qua)
