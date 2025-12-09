def giai_phuong_trinh_bac_nhat(a, b):
    if a == 0:
        if b == 0:
            print("Phương trình vô số nghiệm")
        else:
            print("Phương trình vô nghiệm")
    else:
        x = -b / a
        print("Nghiệm của phương trình là:", x)
a = float(input("nhập số a:"))  
b = float(input("nhập số b:"))
giai_phuong_trinh_bac_nhat(a, b)