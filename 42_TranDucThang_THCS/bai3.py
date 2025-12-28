ds_so_nguyen = [3, 7, 10, 25, 42]

with open("so_nguyen.txt", "w", encoding="utf-8") as f:
    for so in ds_so_nguyen:
        f.write(str(so) + "\n") #str(so) số thành chuôiiiiiiiii

print("Đã ghi danh sách số nguyên vào file so_nguyen.txt")
