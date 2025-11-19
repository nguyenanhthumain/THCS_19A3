#bài 5
#s1
n = int(input("Nhập vào n: "))
S1 = 0
for i in range(1, n+1):
    S1 += i
print("S1 =", S1)


#s2
n = int(input("Nhập vào n: "))
S2 = 1
for i in range(1, n):
    S2 *= i
print("S2 =", S2)


#s3
n = int(input("Nhập vào n: "))
S3 = 0
for i in range(1, n+1):
    S3 += ((-1)**(i+1)) / i
print("S3 =", S3)


#s4
n = int(input("Nhập vào n: "))
S4 = 0
for k in range(0, n+1):
    S4 += k / (k + 2)
print("S4 =", S4)
