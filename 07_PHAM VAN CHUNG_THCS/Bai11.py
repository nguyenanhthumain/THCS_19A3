A = [[1, 2, 3],
    [2, 5, 6],
    [3, 6, 9]
    ]
kq = 0
dcc = 0
dccp1 = 0
dccp2 = 0
n = len(A)
for i in range(n):
    dcc = A[i][i]
    for j in range(n):
        dccp1 += dcc
        dccp1 += A[i][j]
    for j in range(n):
        dccp2 += dcc
        dccp2 += A[j][i]
    if(dccp1 != dccp2):
        print("Ma trận này là ma trận không đặc biệt")
        kq = 1
        break
if(kq != 1): print("Ma trận này là ma trận đặc biệt")