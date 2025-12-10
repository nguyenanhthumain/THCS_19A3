def tim_so_lon_nhat(a, b, c):
    max_val = max(a, b, c)
    if a <= 0 and b <= 0 and c <= 0:
        return -1
    else:
        return max_val