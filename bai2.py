def giai_phuong_trinh_bac_nhat(a,b):
    if a == 0:
        if b == 0:
            print("phương trình vô số nghiệm ")
        else:
            print("phương trinhf vô nghiệm")
    else:
        x = (-b)/a
        print("nghiệm của phương trình",x)
a = float(input("nhập hệ số a :"))
b = float(input("nhập hằng số b :"))
x = giai_phuong_trinh_bac_nhat(a,b)
