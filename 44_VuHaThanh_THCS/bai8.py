can_nang=float(input("Nhap can nang cua ban(kg):"))
chieu_cao=float(input("Nhap chieu cao cua ban(met):"))

bmi=can_nang/(chieu_cao**2)
bmi_lam_tron=round(bmi,2)
print("=============")
print(f"Chi so BMI cua ban la:{bmi_lam_tron}")
print("=============")