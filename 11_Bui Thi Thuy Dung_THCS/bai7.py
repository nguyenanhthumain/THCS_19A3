ten_dang_nhap=input("Nhap ten dang nhap(username):")
mat_khau=input("Nhap mat khau(password):")
username_chinh_xac="admin"
password_chinh_xac="password123"
if (ten_dang_nhap==usernam_chinh_xac) and (mat_khau==password_chinh_xac):
    print("Truy cap thanh cong!")
elif (ten_dang_nhap!=username_chinh_xac):
    print("Truy cap that bai, ten dang nhap khong chinh xac.")
elif (mat_khau!=password_chinh_xac):
    print("Truy cap that bai, mat khau khong chinh xac.")
else:
    print("Truy cap that bai. Vui long kiem tra lai thong tin dang nhap.")
