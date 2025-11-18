'''Bài 3: Viết chương trình nhập vào mẫu số và tử số của một phân số, trả về kết quả phân số đã tối giản '''
a = int(input("Nhập tử: "))
b = int(input("Nhập mẫu: "))
while b == 0:
    b = int(input("Mẫu phải khác 0, nhập lại: "))

dau = 1
if a * b < 0:
    dau = -1

a = abs(a)
b = abs(b)

i = 1
ucln = 1
while i <= a and i <= b: 
    if a % i == 0 and b % i == 0: 
        ucln = i 
    i += 1

tu = (a // ucln) * dau
mau = b // ucln

print(f"phân số tối giản của {a} / {b} là: ",tu,"/",mau)


