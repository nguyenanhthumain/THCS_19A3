s = input("Nhập chuỗi: ")

ket_qua = ""
dang_la_khoang_trang = False

i = 0
while i < len(s):
    if s[i] != ' ':
        ket_qua = ket_qua + s[i]
        dang_la_khoang_trang = False
    else:
        if dang_la_khoang_trang == False and ket_qua != "":
            ket_qua = ket_qua + ' '
            dang_la_khoang_trang = True
    i += 1

# xóa khoảng trắng cuối nếu có
if ket_qua != "" and ket_qua[len(ket_qua) - 1] == ' ':
    ket_qua = ket_qua[:len(ket_qua) - 1]

print("Chuỗi sau khi xử lý:")
print(ket_qua)
