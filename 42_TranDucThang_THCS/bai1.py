with open("vanban.txt", "w", encoding="utf-8") as f:
    f.write("Python là một ngôn ngữ lập trình mạnh mẽ, dễ học và có nhiều ứng dụng. "
            "Nó được sử dụng rộng rãi trong phát triển web, khoa học dữ liệu, trí tuệ nhân tạo "
            "và tự động hóa. Cộng đồng Python rất lớn và hỗ trợ tuyệt vời, với nhiều thư viện "
            "phong phú để giải quyết mọi vấn đề.")

with open("vanban.txt", "r", encoding="utf-8") as f:
    noidung = f.read()

# Đếm tổng số từ bằng cách tách chuỗi với split()
tu = noidung.split()
dem_tu = len(tu)

print("Nội dung tập tin:")
print(noidung)
print("\nTổng số từ trong tập tin là:", dem_tu)