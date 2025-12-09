def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
n = int(input("nhập số nguyên n:"))
if(la_so_nguyen_to(n)):
    print(n, "là số nguyên tố")
else:
    print(n, "không phải là số nguyên tố")


def in_so_nguyen_to_trong_khoang(a, b):
    for x in range(a, b + 1):
        if la_so_nguyen_to(x):
            print(x, end=" ")
a = int(input("Nhập số a: "))
b = int(input("Nhập số b: "))
print(in_so_nguyen_to_trong_khoang(a,b))