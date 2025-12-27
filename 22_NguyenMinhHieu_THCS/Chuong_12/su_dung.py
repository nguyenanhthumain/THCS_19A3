import may_tinh.co_ban
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))

tong = may_tinh.co_ban.cong(a, b)
print(f"tổng của {a} và {b} là: {tong}")
hieu = may_tinh.co_ban.tru(a, b)
print(f"hiệu của {a} và {b} là: {hieu}")

import may_tinh.nang_cao
co_so = float(input("Nhập cơ số: "))
so_mu = float(input("Nhập số mũ: "))
so = float(input("Nhập số tìm căn: "))

poww = may_tinh.nang_cao.luy_thua(co_so, so_mu)
square_root = may_tinh.nang_cao.can_bac_hai(so)

print(f"Luỹ thừa của {a} và {b} là: {poww}")
print(f"Căn bậc hai của {so} là: {square_root}")