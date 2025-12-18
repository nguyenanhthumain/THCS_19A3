n = int(input())
A = []
lonnhat = 0
luu = 0
for i in range(n):
    mangphu = []
    for j in range(n):
        a = int(input())
        mangphu.append(a)
        luu += a
    A.append(mangphu)
    if(luu > lonnhat):
        lonnhat = luu
    luu = 0
print("Hàng có giá trị lớn nhất là",lonnhat)