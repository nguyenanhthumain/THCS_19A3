m = int(input("Nhập số hàng của ma trận A: "))
n = int(input("Nhập số cột của ma trận A: "))
n2 = int(input("Nhập số hàng của ma trận B: "))
p = int(input("Nhập số cột của ma trận B: "))

if n != n2:
    print("Không thể nhân hai ma trận (số cột A ≠ số hàng B)")
else:
    print("Nhập ma trận A:")
    A = []
    for i in range(m):
        row = []
        for j in range(n):
            value = int(input(f"A[{i}][{j}] = "))
            row.append(value)
        A.append(row)
    print("Nhập ma trận B:")
    B = []
    for i in range(n2):
        row = []
        for j in range(p):
            value = int(input(f"B[{i}][{j}] = "))
            row.append(value)
        B.append(row)
    C = []
    for i in range(m):
        row = []
        for j in range(p):
            row.append(0)
        C.append(row)

    # Nhân ma trận
    for i in range(m):
        for j in range(p):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    # In kết quả
    print("Ma trận tích C:")
    for i in range(m):
        for j in range(p):
            print(C[i][j], end=" ")
        print()
