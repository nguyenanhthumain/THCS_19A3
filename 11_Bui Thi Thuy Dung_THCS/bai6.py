nam=int(input("Nhap nam:"))
nam_nhuan=False
if nam%400==0:
    nam_nhuan=True
elif (nam%4==0) and (nam%100!=0):
    nam_nhuan=True
else:
    nam_nhuan=False
if nam_nhuan:
    print(f"Nam{nam} la NAM NHUAN.")
else:
    print(f"Nam{nam} KHONG phai la nam nhuan.")