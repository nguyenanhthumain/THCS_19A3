# Nhap ma tran A
n = int(input("Nhap so dong A: "))
m = int(input("Nhap so cot A: "))

A = []
for i in range(n):
    dong = []
    for j in range(m):
        x = int(input())
        dong.append(x)
    A.append(dong)

# Nhap ma tran B
p = int(input("Nhap so dong B: "))
q = int(input("Nhap so cot B: "))

B = []
for i in range(p):
    dong = []
    for j in range(q):
        x = int(input())
        dong.append(x)
    B.append(dong)

# Kiem tra dieu kien nhan
if m != p:
    print("Khong the nhan hai ma tran")
else:
    # Khoi tao ma tran C
    C = []
    for i in range(n):
        dong = []
        for j in range(q):
            dong.append(0)
        C.append(dong)

    # Nhan ma tran
    for i in range(n):
        for j in range(q):
            for k in range(m):
                C[i][j] = C[i][j] + A[i][k] * B[k][j]

    # In ma tran ket qua
    print("Ma tran ket qua:")
    for i in range(n):
        for j in range(q):
            print(C[i][j], end=" ")
        print()
