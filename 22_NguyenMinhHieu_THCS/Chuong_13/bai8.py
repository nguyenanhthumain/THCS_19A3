import os

os.makedirs('temp_files', exist_ok=True)
print("Đã tạo folder")

file_cux = 'temp_files/file.txt'
with open(file_cux, 'w') as fai:
    fai.write("Hello!!!!!!!!kákdfjlsdhfhsldfh")
print("Đã tạo 'file.txt'")

ten_file_moiws = 'temp_files/new_file.txt'
os.rename(file_cux, ten_file_moiws)
print("Đã đổi tên thành cong!")

loi_no_ra = 'new_file.txt'
os.rename(ten_file_moiws, loi_no_ra)
print("Đã di chuyển thư mục ra ngoài")

os.rmdir('temp_files')
print("Đã xoá folder 'temp_files'")