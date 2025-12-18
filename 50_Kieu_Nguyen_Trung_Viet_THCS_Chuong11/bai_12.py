m = int(input("Nhập số dòng của ma trận A: "))
n = int(input("Nhập số cột của ma trận A: "))

A = []
i = 0
while i < m:
    dong = []
    j = 0
    while j < n:
        x = int(input("Nhập phần tử A: "))
        dong = dong + [x]
        j = j + 1
    A = A + [dong]
    i = i + 1

n2 = int(input("Nhập số dòng của ma trận B: "))
p = int(input("Nhập số cột của ma trận B: "))

if n != n2:
    print("Không thể nhân hai ma trận")
else:
    B = []
    i = 0
    while i < n2:
        dong = []
        j = 0
        while j < p:
            x = int(input("Nhập phần tử B: "))
            dong = dong + [x]
            j = j + 1
        B = B + [dong]
        i = i + 1

    C = []
    i = 0
    while i < m:
        dong = []
        j = 0
        while j < p:
            dong = dong + [0]
            j = j + 1
        C = C + [dong]
        i = i + 1

    i = 0
    while i < m:
        j = 0
        while j < p:
            k = 0
            while k < n:
                C[i][j] = C[i][j] + A[i][k] * B[k][j]
                k = k + 1
            j = j + 1
        i = i + 1

    print("Ma trận kết quả:")
    i = 0
    while i < m:
        print(C[i])
        i = i + 1
