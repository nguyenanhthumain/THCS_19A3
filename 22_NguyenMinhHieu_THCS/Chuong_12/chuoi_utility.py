
def dao_nguoc_chuoi(chuoi):
    reverse_strg = ""
    for i in range(len(chuoi)-1, -1, -1):
        reverse_strg += chuoi[i]
    return reverse_strg

def dem_so_tu(chuoi):
    so_tu = 0
    for i in chuoi + " ":
        if(i == " "):
            so_tu += 1
    return so_tu
