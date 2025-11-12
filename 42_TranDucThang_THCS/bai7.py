# Bài 7

ten_dn = input("Nhập tên đăng nhập: ")
mat_khau = input("Nhập mật khẩu: ")

quyen_truy_cap = (ten_dn == "admin") and (mat_khau != "password123")

print("Quyền truy cập hợp lệ: ", quyen_truy_cap)