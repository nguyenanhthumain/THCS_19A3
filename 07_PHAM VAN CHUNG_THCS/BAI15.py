def oidoioi(n):
    if(n < 2): return False
    for i in range(2, int(n**0.5) + 1):
        if(n % i == 0):
            return False
    return True
n = int(input("Nhập vào số n: "))
print("Số Nguyên Tố Hả ",oidoioi(n))
for i in range(100, 501):
    if oidoioi(i):
        print(i, end=' ')