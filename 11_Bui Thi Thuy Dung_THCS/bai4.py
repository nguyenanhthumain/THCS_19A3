ty_gia_USD=24500
so_tien_vnd=float(input("Nhap so tien(VND) ban muon chuyen doi:"))
so_tien_usd=so_tien_vnd/ty_gia_USD
so_tien_usd_lam_tron=round(so_tien_usd,2)
print(f"Voi {so_tien_vnd:,} VND, ban doi duoc {so_tien_usd_lam_tron} USD.")