a=float(input("Nhap gia san pham"))
soluong=int(input("Nhap so luong:"))
thue=10/100
vat=a*soluong*thue
tongtien=a*soluong+vat
ttlt=round(tongtien,2)
print("tong tien phai tra la:",ttlt)