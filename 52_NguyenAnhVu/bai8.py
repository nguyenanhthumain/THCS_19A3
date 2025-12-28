import os

os.mkdir("temp_files")

# Tạo file trong thư mục
with open("temp_files/file.txt", "w") as f:
    f.write("File tam")

# Đổi tên file
os.rename("temp_files/file.txt", "temp_files/new_file.txt")

# Di chuyển file ra thư mục hiện tại
os.rename("temp_files/new_file.txt", "new_file.txt")

# Xóa thư mục temp_files
os.rmdir("temp_files")

print("xong đi chơi")
