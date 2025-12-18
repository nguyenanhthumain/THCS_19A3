#Bài 7: Viết chương trình tìm ra tất cả các cặp số trong danh sách có tổng bằng một
#giá trị cho trước.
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
target = int(input("Nhập giá trị tổng cần tìm: "))

print("Các cặp số có tổng bằng", target, ":")
for i in range(len(ds)):
    for j in range(i+1, len(ds)):
        if ds[i] + ds[j] == target:
            print(ds[i], ds[j])