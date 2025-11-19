n =int(input())
s1 = 0
for i in range(n+1):
    s1 += i
s2 = 1
for i in range(1,n):
    s2 = s2 * i
s3 = 0
for i in range(1, n + 1):
    s3 += ((-1)**(i + 1)) / i
s4 = 0
for i in range(n + 1):
    s4 += i / (i + 2)
print(s1)
print(s2)
print(s3)
print(s4)