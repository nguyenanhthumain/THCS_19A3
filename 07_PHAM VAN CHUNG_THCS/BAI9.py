n = int(input())
A = []
tong = 0
for i in range(n):
    mangphu = []
    for j in range(n):
        mangphu.append(int(input()))
    A.append(mangphu)
for i in range(n):
    tong += A[n - i - 1][i]
print(tong)