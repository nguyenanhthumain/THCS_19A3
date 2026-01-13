def kiem_tra_so_armstrong(n):
    tong = 0
    so = n
    
    while so > 0:
        chuso = so % 10     
        tong += chuso ** 3    
        so //= 10             
    
    return tong == n

so = int(input("Nhập số cần kiểm tra: "))
print(kiem_tra_so_armstrong(so))