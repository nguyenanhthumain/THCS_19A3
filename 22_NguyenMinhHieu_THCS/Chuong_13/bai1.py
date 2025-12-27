with open('vanban.txt', 'w', encoding = 'utf-8') as file:
    file.writelines(["Python là một ngôn ngữ lập trình mạnh mẽ, dễ học và có nhiều ứng dụng.\n"
                    "Nó được sử dụng rộng rãi trong phát triển web, khoa học dữ liệu, trí tuệ nhân tạo và tự động hóa.\n"
                    "Cộng đồng Python rất lớn và hỗ trợ tuyệt vời, với nhiều thư viện phong phú để giải quyết mọi vấn đề."])

with open('vanban.txt', 'r', encoding = 'utf-8') as file:
    content = file.read()
    print(content)
    words_list = content.split()
    a = len(words_list)
    print(a)