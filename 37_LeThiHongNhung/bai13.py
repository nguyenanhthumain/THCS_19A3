n = int(input("Nhap so dong: "))
m = int(input("Nhap so cot: "))

a = []

# Nhap ma tran
for i in range(n):
    dong = []
    for j in range(m):
        x = int(input())
        dong.append(x)
    a.append(dong)

# Kiem tra ma tran don vi
if n != m:
    print("Khong phai ma tran don vi")
else:
    la_don_vi = True
    for i in range(n):
        for j in range(m):
            if i == j:
                if a[i][j] != 1:
                    la_don_vi = False
            else:
                if a[i][j] != 0:
                    la_don_vi = False

    if la_don_vi:
        print("La ma tran don vi")
    else:
        print("Khong phai ma tran don vi")
