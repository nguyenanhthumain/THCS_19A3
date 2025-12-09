def kiem_tra_so_armstrong(n):
    tong = 0
    for chu_so in str(n):    
        tong += int(chu_so) ** 3
    return tong == n
print(kiem_tra_so_armstrong(153))  
print(kiem_tra_so_armstrong(123))  
    