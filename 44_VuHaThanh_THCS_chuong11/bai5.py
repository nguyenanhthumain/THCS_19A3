a = int(input("Nhập số phần tử: "))
b = []
for i in range(a):
    b.append(int(input(f"a[{i}] = ")))
ket_qua = []
for x in b:
    ton_tai = False
    for y in ket_qua:
        if x == y:

            ton_tai = True
            break
    if not ton_tai:
        ket_qua.append(x)
print("Danh sách sau khi loại trùng:")
print(ket_qua)