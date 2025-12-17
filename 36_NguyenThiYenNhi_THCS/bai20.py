n = int(input("Nhập số học sinh: "))
diem = {}
for i in range(n):
    ten = input("Nhập tên: ")
    d = int(input("Nhập điểm: "))
    diem[ten] = d
print("Các học sinh có điểm > 50:")
for ten in diem:          
    if diem[ten] > 50:    
        print(ten, ":", diem[ten])