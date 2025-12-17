n = int(input("Số sinh viên: "))
d = {}
for i in range(n):
    ten = input("Tên: ")
    diem = int(input("Điểm: "))
    d[ten] = diem
nhom = {}
for ten in d:
    diem = d[ten]
    if diem not in nhom:
        nhom[diem] = [ten]
    else:
        nhom[diem].append(ten)
print(nhom)
