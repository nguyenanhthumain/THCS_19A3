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

# Kiem tra doi xung
if n != m:
    print("Khong phai ma tran doi xung")
else:
    doi_xung = True
    for i in range(n):
        for j in range(i + 1, n):
            if a[i][j] != a[j][i]:
                doi_xung = False

    if doi_xung:
        print("La ma tran doi xung")
    else:
        print("Khong phai ma tran doi xung")
