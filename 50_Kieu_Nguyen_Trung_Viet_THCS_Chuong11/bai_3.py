chuoi = input("Nhập chuỗi: ")

ket_qua = ""
ky_tu_truoc = ""

for ky_tu in chuoi:
    if ky_tu != ' ':
        ket_qua = ket_qua + ky_tu
        ky_tu_truoc = ky_tu
    else:
        if ky_tu_truoc != ' ' and ky_tu_truoc != "":
            ket_qua = ket_qua + ' '
            ky_tu_truoc = ' '

print("Chuỗi sau khi xóa khoảng trắng thừa:")
print(ket_qua)
