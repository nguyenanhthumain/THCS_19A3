m = int(input("Số hàng A: "))
n = int(input("Số cột A (số hàng B): "))
k = int(input("Số cột B: "))
A = []
for i in range(m):
    row = []
    for j in range(n):
        row.append(int(input(f"A[{i}][{j}] = ")))
    A.append(row)
B = []
for i in range(n):
    row = []
    for j in range(k):
        row.append(int(input(f"B[{i}][{j}] = ")))
    B.append(row)
C = []
for i in range(m):
    row = []
    for j in range(k):
        tong = 0
        for k in range(n):
            tong += A[i][k] * B[k][j]
        row.append(tong)
    C.append(row)
print("Ma trận tích:")
for row in C:
    print(row)
