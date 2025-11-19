def tim_uoc_chung_lon_nhat():
    a=int(input("Nhap so nguyen thu nhat(A):"))
    b=int(input("Nhap so nguyen thu hai(B):"))
    x=abs(a)
    y=abs(b)
    while y:
        x, y=y, x%y
    ucln=x
    print(f"Uoc chung lon nhat cua{a} va {b} la:{ucln}")
    

