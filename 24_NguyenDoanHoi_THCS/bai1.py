
gia_san_pham = 25000
so_luong = 5
gia_san_pham = float(input("Nhập giá sản phẩm (VND): "))
so_luong = int(input("Nhập số lượng mua: "))
tong_chi_phi = gia_san_pham * so_luong
thue_vat = tong_chi_phi * 0.10
tong_tien = tong_chi_phi + thue_vat
print(f"Tổng chi phí chưa thuế: {tong_chi_phi:.2f} VND")
print(f"Thuế VAT (10%): {thue_vat:.2f} VND")
print(f"Tổng tiền phải trả: {tong_tien:.2f} VND")