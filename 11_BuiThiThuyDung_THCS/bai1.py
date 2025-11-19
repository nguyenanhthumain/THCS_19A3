import math
def kiem_tra_so_chinh_phuong():
    n=int(input("Nhap mot so nguyen duong n:"))
    if n<0:
        print("Vui long nhap mot so nguyen duong.")
        return
    can_bac_hai=math.isqrt(n)
    if can_bac_hai*can_bac_hai==n:
        print(f"So {n} la so chinh phuong.")
    else:
        print(f"So {n} KHONG phai la so chinh phuong.")
