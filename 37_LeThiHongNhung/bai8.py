def tim_so_le_lon_nhat(a, b, c):
    so_le = []  # lưu các số lẻ

    # kiểm tra từng số
    if a % 2 != 0:
        so_le.append(a)
    if b % 2 != 0:
        so_le.append(b)
    if c % 2 != 0:
        so_le.append(c)

    # nếu không có số lẻ
    if len(so_le) == 0:
        return -1
    
    # trả về số lẻ lớn nhất
    return max(so_le)


# Ví dụ sử dụng
print(tim_so_le_lon_nhat(3, 8, 5))  # 5
print(tim_so_le_lon_nhat(2, 10, 4)) # -1
