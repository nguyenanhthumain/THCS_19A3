#Bài 4: Viết chương trình tìm giá trị lớn thứ hai trong một danh sách các số nguyên.
n = int(input("Nhập số phần tử: "))

a = []
for i in range(n):
    x = int(input())
    a = a + [x] 

lon_nhat = a[0]
lon_thu_hai = a[0]

for i in range(1, n):
    if a[i] > lon_nhat:
        lon_thu_hai = lon_nhat
        lon_nhat = a[i]
    elif a[i] != lon_nhat and a[i] > lon_thu_hai:
        lon_thu_hai = a[i]

print("Giá trị lớn thứ hai là:", lon_thu_hai)
