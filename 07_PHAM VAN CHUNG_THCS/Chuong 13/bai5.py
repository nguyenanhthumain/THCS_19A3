import os
def sao_chep(nguon, dich):
    CHUNK_SIZE = 1024
    with open(nguon, 'rb') as f_src, open(dich, 'wb') as f_dest:
        while True:
            chunk = f_src.read(CHUNK_SIZE)
            if not chunk:
                break
            f_dest.write(chunk)
print("--- CHƯƠNG TRÌNH SAO CHÉP TẬP TIN ---")
file_nguon = "Chuong 13/oidoioi1.txt"
file_dich = "Chuong 13/oidoioi2.txt"
sao_chep(file_nguon, file_dich)