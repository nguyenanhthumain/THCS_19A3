'''
Bài 7: Viết hàm tinh_tong_so_hoan_hao(a, b) nhận vào hai số nguyên dương a và b  (với a <= b). 
Hàm sẽ tính và trả về tổng của tất cả các số hoàn hảo trong khoảng từ a  đến b. 
'''
def so_hoan_hao(n):
    tong = 0
    if n <= 0: 
        return False
    for i in range(1,n ):
        if n % i == 0:
            tong += i
    return tong == n

def tinh_so_hoan_hao(a,b):
    tong = 0
    for n in range(a , b+1):
        if so_hoan_hao(n):
            tong += n
    return tong