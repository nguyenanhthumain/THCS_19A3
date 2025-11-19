def gcd(a, b):
    a, b=abs(a), abs(b)
    while b:
        a, b=b, a%b
    return a
def rut_gon_phan_so():
    tu_so=int(input("Nhap tu so:"))
    mau_so=int(input("Nhap mau so:"))
    if mau_so==0:
        print("Loi: Mau so phai khac 0.")
        return
    ucln=gcd(tu_so, mau_so)
    tu_so_rut_gon=tu_so//ucln
    mau_so_rut_gon=mau_so//ucln
    if mau_so_rut_gon<0:
        tu_so_rut_gon= -tu_so_rut_gon
        mau_so_rut_gon= -mau_so_rut_gon
    print(f"Phan so goc: {tu_so}/{mau_so}")
    print(f"Phan so da rut gon la:{tu_so_rut_gon}/{mau_so_rut_gon}")
    