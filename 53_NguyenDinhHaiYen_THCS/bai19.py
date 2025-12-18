n = int(input("Nhập số lượng sinh viên: "))
sinh_vien = {}
for i in range(n):
    ten = input(f"Nhập tên sinh viên thứ {i+1}: ")
    diem = int(input(f"Nhập điểm của {ten}: "))
    sinh_vien[ten] = diem
nhom_theo_diem = {}
for ten in sinh_vien:
    diem = sinh_vien[ten]
    if diem not in nhom_theo_diem:
        nhom_theo_diem[diem] = [ten]  
    else:
        nhom_theo_diem[diem].append(ten) 

print("\nNhóm sinh viên theo điểm:")
for diem in nhom_theo_diem:
    print(f"Điểm {diem}: {nhom_theo_diem[diem]}")
