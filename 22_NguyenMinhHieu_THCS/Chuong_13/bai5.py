with open('file_nguon.txt', 'w', encoding='utf-8') as file:
    file.write("Hello World!")
with open('file_copy.txt', 'w', encoding='utf-8') as file:
    pass

with open('file_nguon.txt', 'rb') as file_src:
    with open('file_copy.txt', 'wb') as file_coppy:
        while True:
            khoang = file_src.read(1024)
            if not khoang:
                break
            file_coppy.write(khoang)
print("Sao chép tập tin thành công!")
