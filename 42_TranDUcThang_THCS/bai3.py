'''
Bài 3: Viết hàm kiem_tra_so_armstrong(n) nhận vào một số nguyên dương n. Hàm  này sẽ trả về True nếu n là số Armstrong 
(tổng các lũy thừa bậc
 3 của các chữ số của  nó bằng chính nó, ví dụ: 153) và False nếu không.
'''

def kiem_tra_so_armstrong(n):
    tong_bac_3 = 0
    so = n
    while so > 0:
        tinh = so % 10
        tong_bac_3 += tinh ** 3
        so //= 10
    return tong_bac_3 == n 
