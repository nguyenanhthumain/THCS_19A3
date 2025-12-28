def tim_so_le_lon_nhat(a, b, c):
    so_le = []          

    if a % 2 == 1:
        so_le.append(a)
    if b % 2 == 1:
        so_le.append(b)
    if c % 2 == 1:
        so_le.append(c)

    if len(so_le) == 0:
        return -1

    return max(so_le)

print(tim_so_le_lon_nhat(3, 8, 5))   
print(tim_so_le_lon_nhat(2, 4, 6))   
