def kiem_tra_so_armstrong(n):
    str_n = str(n)
    check = 0
    for i in str_n:
        digit = int(i)
        check += digit**3
    if check == n:
        return True
    else:  
        return False
n = int(input("Nhập số ngyuyên dương n : "))
if kiem_tra_so_armstrong(n):
    print(f"{n} là số Armstrong")
else:
    print(f"{n} không phải là số Armstrong")