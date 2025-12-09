def tinh_tong_chu_so(n):
    # Điều kiện dừng
    if n < 10:
        return n
    # Gọi đệ quy
    return n % 10 + tinh_tong_chu_so(n // 10)


# Ví dụ sử dụng
print(tinh_tong_chu_so(3582))  # 3+5+8+2 = 18
print(tinh_tong_chu_so(471))   # 4+7+1 = 12
