def la_so_hoan_hao(n):
    tong = 0
    for i in range(1, n):
        if n % i == 0:
            tong += i
    return tong == n


def tinh_tong_so_hoan_hao(a, b):
    tong = 0
    for k in range(a, b + 1):
        if la_so_hoan_hao(k):
            tong += k
    return tong
a = int(input("nhập số nguyên dương a:"))
b = int(input("nhập số nguyên dương b:"))
print("tổng số hoàn hảo là:",tinh_tong_so_hoan_hao(a,b))