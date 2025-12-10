def so_hoan_hao(n):
    tong = 0
    for i in range(1, n):
        if(n % i == 0):
            tong += i
    if(tong == n):
        return True
    else:
        return False
def tinh_tong_so_hoan_hao(a, b):
    tong_hoan_hao = 0
    for num in range(a, b + 1):
        if so_hoan_hao(num):
            tong_hoan_hao += num
    return tong_hoan_hao
a = int(input("Nhập số nguyên dương a: "))
b = int(input("Nhập số nguyên dương b: "))
print(f"Tổng các số hoàn hảo trong khoảng từ {a} đến {b} là: {tinh_tong_so_hoan_hao(a, b)}")