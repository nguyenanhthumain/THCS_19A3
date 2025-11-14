gia_bac_1=1678
gia_bac_2=1734
gia_bac_3=2014
so_kwh=int(input("Nhap so kWh dien da tieu thu:"))
tong_tien=0
if so_kwh>200:
    so_kwh_bac_3=so_kwh-200
    tien_bac_3=so_kwh_bac_3*gia_bac_3
    tong_tien=tong_tien+tien_bac_3
    so_kwh=200
if so_kwh>100:
    so_kwh_bac_2=so_kwh-100
    tien_bac_2=so_kwh_bac_2*gia_bac_2
    tong_tien=tong_tien+tien_bac_2
    so_kwh=100
if so_kwh>0:
    tien_bac_1=so_kwh*gia_bac_1
    tong_tien=tong_tien+tien_bac_1
print("=================")
print(f"Tong so tien dien phai tra la:{tong_tien:,}vnd")
print("=================")
