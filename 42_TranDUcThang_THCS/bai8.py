'''Bài 8: Viết hàm tim_so_le_lon_nhat(a, b, c) nhận vào ba số nguyên. 
Hàm sẽ trả về số lẻ lớn nhất trong ba số đó. Nếu không có số lẻ nào, 
hàm trả về một giá trị đặc biệt  (ví dụ: -1) để báo hiệu. '''
def tim_so_le_lon_nhat(a,b,c):
    so_lon_nhat = -1
    if a % 2 != 0 :
        so_lon_nhat = a
    if b % 2 != 0 :
        so_lon_nhat = b
    if c % 2 != 0:
        so_lon_nhat = c
    return so_lon_nhat
    