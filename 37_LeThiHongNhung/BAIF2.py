def giai_phuong_trinh_bac_nhat(a, b):
    if a == 0:
        if b == 0:
            print("Phương trình có vô số nghiệm.")
        else:
            print("Phương trình vô nghiệm.")
    else:
        x = -b / a
        print(f"Nghiệm của phương trình là: x = {x}")

# VD
giai_phuong_trinh_bac_nhat(2, -4)   # Kết quả: x = 2.0
giai_phuong_trinh_bac_nhat(0, 5)    # Vô nghiệm
giai_phuong_trinh_bac_nhat(0, 0)    # Vô số nghiệm

