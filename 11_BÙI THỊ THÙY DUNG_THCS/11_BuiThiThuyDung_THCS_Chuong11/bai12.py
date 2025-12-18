n, m = map(int, input().split())
A = []
for i in range(n):
    A.append(list(map(int, input().split())))
m2, p = map(int, input().split())
B = []
for i in range(m2):
    B.append(list(map(int, input().split())))
if m != m2:
    print("Không nhân được")
else:
    C = [[0]*p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            for k in range(m):
                C[i][j] += A[i][k] * B[k][j]
    print(C)