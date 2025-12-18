s = input("Nhập chuỗi: ")

ket_qua = ""
dang_cach = False

for ch in s:
    if ch != " ":
        ket_qua = ket_qua + ch
        dang_cach = False
    else:
        if dang_cach == False and ket_qua != "":
            ket_qua = ket_qua + " "
            dang_cach = True

print("Chuỗi sau khi xử lý:")
print(ket_qua)