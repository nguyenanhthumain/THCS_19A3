def tim_so_le_lon_nhat(a, b, c):
    lon_nhat = -1
    for n in (a, b, c):
        if n % 2 != 0:
            if n > lon_nhat:
                lon_nhat = n
    return lon_nhat
print(tim_so_le_lon_nhat(7,8,9))            
