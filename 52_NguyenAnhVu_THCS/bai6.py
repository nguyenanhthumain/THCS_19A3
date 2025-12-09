def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(la_so_nguyen_to(11))  
print(la_so_nguyen_to(15))

def in_so_nguyen_to_trong_khoang(a,b):
    for n in range (a,b + 1):
        if la_so_nguyen_to(n):
            print(n, end=' ')
in_so_nguyen_to_trong_khoang(10,30)