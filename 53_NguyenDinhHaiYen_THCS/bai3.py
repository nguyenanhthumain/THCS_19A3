danh_sach_so_nguyen = [1,7,9,10,45,78]
with open("so_nguyen.txt","w",encoding = "utf-8") as f :
    for so in danh_sach_so_nguyen:
        f.write(str(so) + "\n")
print("đã ghi danh sách số nguyên vào file so_nguyen.txt")