danh_sach_so_nguyen = [5,10,15,20,25,30]
with open ("so_nguyen.txt", "w", encoding = "utf-8") as f:
    for so in danh_sach_so_nguyen:
     f.write(str(so) + "\n")
print(" danh sách số nguyên vào file so_nguyen.txt")