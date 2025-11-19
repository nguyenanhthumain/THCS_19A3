n = int(input("nhập vào n: "))
s1 = 0
for i in range(1,n+1):
    s1 += i
print("s1 =",s1)

n = int(input("nhập vào n: "))
s2 = 1
for i in range(1,n):
    s2 *= i
print("s2 =",s2)

n = int(input("nhập vào n: "))
s3 = 0
for i in range(1,n+1):
    s3 +=((-1)**(i+1)) /i
print("s3 =",s3)

n = int(input("nhập vào n: "))
s4 = 0
for k in range(0, n+1):
    s4 += k / (k+2)
print("s4 = ",s4)