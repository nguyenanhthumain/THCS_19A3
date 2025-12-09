def la_so_hoan_hao(n):
    if n < 2:
        return False
    tong = 1  # 1 luôn là ước của mọi số > 1
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            tong += i
            if i != n // i:
                tong += n // i
    return tong == n


def tinh_tong_so_hoan_hao(a, b):
    tong = 0
    for num in range(a, b + 1):
        if la_so_hoan_hao(num):
            tong += num
    return tong


# VD    
print(tinh_tong_so_hoan_hao(100, 1000)) 
