s = input("Nhập chuỗi: ")
ket_qua = ""
da_co_khoang_trang = False
for i in s:
    if i == ' ':
        if not da_co_khoang_trang:
            ket_qua += i
        da_co_khoang_trang = True
    else:
        ket_qua += i
        da_co_khoang_trang = False
print("Chuỗi sau khi xử lý:")
print(ket_qua)