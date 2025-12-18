dicne = {"chung": 3,
         "hung": 5,
         "van": 2,
         "thao": 3,
         "hoa":2}
dk = int(input("Nhập độ dieukien: "))
luu = {}
for i in dicne:
    if dicne[i] > dk:
        luu.update({i: dicne[i]})
print("Các mục có giá trị lớn hơn độ điều kiện là:", luu)