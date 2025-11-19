a = int(input("a = "))
b = int(input("b = "))
UCLN = 0
if(a <= b):
    ln = b
else:
    ln = a
for i in range(1, ln + 1):
    if(a % i == 0 and b % i == 0):
        UCLN = i
print(a / UCLN, " / " , b / UCLN)-5