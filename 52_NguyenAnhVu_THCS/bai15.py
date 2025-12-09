def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) +1):
        if n % i == 0:
            return False
    return True

n = int(input(" Nhập số nguyên dương :"))
print("n la số nguyên tố ?",la_so_nguyen_to(n))
print("Các số nguyên tố trong khoảng [100, 500]:")
print("="*5 + ">")
for n in range (100,501):
    if la_so_nguyen_to(n):
        print(n, end=' ')
        


