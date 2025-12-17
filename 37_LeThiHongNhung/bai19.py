n = int(input("Nhap so sinh vien: "))

d = {}

# Nhap ten va diem
for i in range(n):
    ten = input("Nhap ten: ")
    diem = int(input("Nhap diem: "))
    d[ten] = diem

# Nhom sinh vien theo diem
nhom = {}

for ten in d:
    diem = d[ten]
    if diem in nhom:
        nhom[diem].append(ten)
    else:
        nhom[diem] = [ten]

# In ket qua
print("Dictionary nhom theo diem:")
print(nhom)
