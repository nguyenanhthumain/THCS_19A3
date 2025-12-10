def tim_so_le_nho_nhat(a, b, c):
    slnn = 0
    for num in (a, b, c):
        if num % 2 != 0:
            if slnn == 0 or num < slnn:
                slnn = num
    if(slnn != 0): return slnn
    else: return -1
a = int(input("Nhập số nguyên dương a: "))
b = int(input("Nhập số nguyên dương b: "))
c = int(input("Nhập số nguyên dương c: "))
print(tim_so_le_nho_nhat(a, b, c))