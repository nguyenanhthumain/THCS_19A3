
n = int(input("Nhập số lượng sinh viên: "))

sinh_vien = {}
for i in range(n):
    ten = input("Nhập tên sinh viên: ")
    diem = int(input("Nhập điểm của sinh viên: "))
    sinh_vien[ten] = diem

ket_qua = {}
for ten in sinh_vien:
    diem = sinh_vien[ten]
    if diem in ket_qua:
        ket_qua[diem] = ket_qua[diem] + [ten]   
    else:
        ket_qua[diem] = [ten]                   

print("Dictionary ban đầu:", sinh_vien)
print("Dictionary sau khi nhóm theo điểm:", ket_qua)