'''Bài 15: Nhập vào một số nguyên dương n, viết hàm kiểm tra xem n có phải là số nguyên tố hay không? 
Sau đó in ra các số nguyên tố trong khoảng [100, 500].'''
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2,n):
        if n % i == 0:
            return False
    return True

print("các số nguyên tố 100 đến 500")
for i in range(100,500+1):
    if la_so_nguyen_to(i):
        print(i)