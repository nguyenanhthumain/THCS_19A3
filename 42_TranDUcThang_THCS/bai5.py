'''Bài 5: Viết hàm kiem_tra_so_doi_xung(n) nhận vào một số nguyên dương n. 
Hàm sẽ trả về True nếu n là số đối xứng (khi đọc xuôi hay ngược đều giống nhau, ví dụ: 121,  353) 
và False nếu không. '''

def kiem_tra_so_doi_xung(n):
    so_dao = 0
    so = n
    while n > 0 :
        lay_so_cuoi = so % 10 
        so_dao = so_dao * 10 + lay_so_cuoi
        so //= 10
        return so_dao == n 