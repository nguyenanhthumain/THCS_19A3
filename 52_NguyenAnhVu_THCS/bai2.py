def giai_phuong_trinh_bac_nhat(a, b):
    if a==0:
        if b==0:
            print("Phương trình vô số nghiệm")
        else:
            print("Phương trình vô nghiệm")
    else:
        x = -b / a
        print("="*30)
        print("Nghiệm của phương trình là:")
        print("x =", x)
giai_phuong_trinh_bac_nhat(2,5 )