#Bài 5: Viết chương trình loại bỏ tất cả các phần tử trùng lặp trong một danh sách và
#giữ nguyên thứ tự xuất hiện.
# Nhập danh sách số nguyên từ bàn phím (cách nhau bởi khoảng trắng)
s = input("Nhập các số nguyên cách nhau bởi khoảng trắng: ")
ds = []
so = ""
for ch in s:
    if ch != " ":
        so += ch
    else:
        if so != "":
            ds.append(int(so))
            so = ""
if so != "":
    ds.append(int(so))
ket_qua = []
for x in ds:
    da_co = False
    for y in ket_qua:
        if x == y:
            da_co = True
            break
    if not da_co:
        ket_qua.append(x)
print("Danh sách sau khi loại bỏ trùng lặp:")
for x in ket_qua:
    print(x, end=" ")