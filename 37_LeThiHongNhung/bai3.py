def cong(a,b):
    return a + b
def tru(a,b):
    return a - b

import math
def luy_thua(co_so,so_mu):
    return co_so ** so_mu
def can_bac_hai(so):
    return math.sqrt(so)
    from may_tinh.co_ban import cong, tru
    from may_tinh.nang_cao import luy_thua, can_bac_hai

# Kiểm tra các hàm cơ bản
print("Cộng:", cong(5, 3))            #kết quả: Cộng: 8    
print("Trừ:", tru(5, 3))                       #Trừ: 2

# Kiểm tra các hàm nâng cao
print("Lũy thừa:", luy_thua(2, 4))        #kết quả: Lũy thừa: 16
print("Căn bậc hai:", can_bac_hai(16))             #Căn bậc hai: 4.0
