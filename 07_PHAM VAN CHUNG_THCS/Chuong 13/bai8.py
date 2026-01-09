import os
if not os.path.exists("Chuong 13/temp_files"):
    os.mkdir("Chuong 13/temp_files")
with open("Chuong 13/temp_files/file.txt", 'w') as f:
    f.write("")
os.rename("Chuong 13/temp_files/file.txt", "Chuong 13/temp_files/new_file.txt")
os.rename("Chuong 13/temp_files/new_file.txt", "Chuong 13/new_file.txt")
os.rmdir("Chuong 13/temp_files")