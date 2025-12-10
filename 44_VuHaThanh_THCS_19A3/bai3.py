def kiem_tra_so_armstrong(n):
    tong = 0
    for i in str(n):
        tong += int(i) ** 3
    return tong == n
n = int(input("nhập số nguyên dương n:"))
print("kiểm tra số armstrong:", kiem_tra_so_armstrong(n))