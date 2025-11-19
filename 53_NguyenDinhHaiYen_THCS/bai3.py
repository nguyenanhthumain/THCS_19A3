a = int(input("nhập tử: "))
b = int(input("nhập mẫu: "))
while b == 0:
    b = int(input("mẫu phải khác 0, nhập lại: "))
dau = 1
if a * b < 0:
    dau = -1
a = abs(a)
b = abs(b)
i = 1
UCLN = 1
while i <= a and i <= b :
    if a % i == 0 and b % i == 0:
        UCLN = i
    i += 1
tu = (a // UCLN ) * dau
mau = b // UCLN
print(f"phân số tối giản của {a} / {b} là: ",tu,"/", mau)