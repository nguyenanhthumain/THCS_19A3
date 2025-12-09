def kiem_tra_so_armstrong(n):
    tong = 0
    temp = n
    while temp > 0:
        digit = temp % 10        # lấy chữ số cuối
        tong += digit ** 3       # lũy thừa bậc 3 rồi cộng vào tổng
        temp //= 10              # bỏ chữ số cuối
    
    return tong == n

# VD
print(kiem_tra_so_armstrong(153))   # True
print(kiem_tra_so_armstrong(123))   # False
