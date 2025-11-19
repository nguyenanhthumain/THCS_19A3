n = int(input("So 1 : "))
N = int(input("So 2 : "))
KQ = 0
mac = 0
if(n <= N):
    mac = N
else:
    mac = n
for i in range(1, mac + 1):
    if(n % i == 0 and N % i == 0):
        KQ = i
print(KQ)