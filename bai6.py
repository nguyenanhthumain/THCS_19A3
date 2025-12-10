def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
def in_so_nguyen_to_trong_khoang(a, b):
   if a > b:
        a, b = b, a
        print(f"\nBài 6: Các số nguyên tố trong khoảng [{a}, {b}] là:")
        so_nguyen_to_list = []
        for n in range(a, b + 1):
            if la_so_nguyen_to(n):
                so_nguyen_to_list.append(n)
                return ", ".join(map(str, so_nguyen_to_list))