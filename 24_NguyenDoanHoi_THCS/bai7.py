


username = input("Nhập tên đăng nhập: ")
password = input("Nhập mật khẩu: ")

if username == "admin" and password != "password123":
    print("Đăng nhập thành công!")
else:
    print("Đăng nhập thất bại!")