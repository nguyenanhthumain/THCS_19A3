n = int(input())
m = int(input())
A = []
tong = 0
luu = 0
if(n == m):
    for i in range(n):
        mangphu = []
        for j in range(m):
            mangphu.append(int(input()))
        A.append(mangphu)
    print("Ma trận vuông")
    for i in range(n):
        if(A[i][i] != 1):
            print("Ma trận không đơn vị")
            luu = 1
            break
        for j in range(m):
            tong += A[i][j]
    if(luu != 1):
        if(tong == n):
            print("Ma trận đơn vị")
        else:
            print("Ma trận không đơn vị")
else:
    print("Ma trận không vuông")