def tim_so_le_lon_nhat(a, b, c):
    so_le_lon_nhat = -1

    if a % 2 == 1:
        so_le_lon_nhat = a

    if b % 2 == 1:
        if b > so_le_lon_nhat:
            so_le_lon_nhat = b

    if c % 2 == 1:
        if c > so_le_lon_nhat:
            so_le_lon_nhat = c

    return so_le_lon_nhat
a = int(input("nhập số a:"))
b = int(input("nhập số b:"))
c = int(input("nhập số c:"))
print("số lẻ lớn nhất là", tim_so_le_lon_nhat(a,b,c))