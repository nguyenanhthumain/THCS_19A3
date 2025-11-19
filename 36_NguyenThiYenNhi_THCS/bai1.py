gia = float(input("Nhập giá sản phẩm: "))
so_luong = int(input("Nhập số lượng mua: "))
tong_chi_phi = gia * so_luong
thue_vat = tong_chi_phi * 0.10
tong_tien_phai_tra = round(tong_chi_phi + thue_vat, 2)
print("Tổng tiền phải trả (gồm VAT 10%):", tong_tien_phai_tra)
