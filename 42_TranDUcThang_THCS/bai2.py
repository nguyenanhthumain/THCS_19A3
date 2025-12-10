'''Bài 2: Viết hàm giai_phuong_trinh_bac_nhat(a, b) nhận vào hai hệ số a và b của  phương trình ax+b=0. Hàm sẽ in ra nghiệm của phương trình hoặc thông báo vô  nghiệm/vô số nghiệm. '''
def giai_phuong_trinh_bac_nhat(a, b):
    if a == 0:
        if b == 0:
            return "Phương trình có vô số nghiệm."
        else:
            return "Phương trình vô nghiệm."
    else:
        nghiem = -b / a
        return f"Nghiệm của phương trình là: x = {nghiem}"