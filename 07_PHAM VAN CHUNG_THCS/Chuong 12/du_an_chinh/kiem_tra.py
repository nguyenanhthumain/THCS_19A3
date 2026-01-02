import sys
sys.path.append("C:/Users/Phamv/Desktop/BT Chuong 12 - 13/Chuong 12/thu_vien_chung")
import xu_ly_so
n = int(input("Nhập số nguyên n = "))
if(xu_ly_so.kiem_tra_so_nguyen_to(n)):
    print(f"{n} là số nguyên tố")
else:
    print(f"{n} không phải là số nguyên tố")