import os
os.makedirs("du_lieu/van_ban",exist_ok = True)
# tạo file rỗng
open("du_lieu/van_ban/file1.txt","w").close()
open("du_lieu/van_ban/file2.txt","w").close()
# in cấu trúc thư mục
print(" nội dung thư mục du_lieu")
print(os.listdir("du_lieu"))
print("nội dung thư mục van_ban")
print(os.listdir("du_lieu/van_ban"))