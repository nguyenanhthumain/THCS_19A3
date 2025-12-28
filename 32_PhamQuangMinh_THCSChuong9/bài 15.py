def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

n = int(input("Nhập số nguyên dương n: "))

if la_so_nguyen_to(n):
    print(n, "là số nguyên tố.")
else:
    print(n, "không phải số nguyên tố.")

print("Các số nguyên tố từ 100 đến 500 là:")
for i in range(100, 501):
    if la_so_nguyen_to(i):
        print(i, end=" ")