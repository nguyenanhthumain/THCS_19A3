input_file = "Chuong 13/san_pham.txt"
output_file = "Chuong 13/san_pham.txt"
id_can_tim = input("Nhập ID cần sửa: ").strip()
gia_moi = input("Nhập Giá Mới: ").strip()
try:
    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()
    new_lines = []
    found = False
    for line in lines:
        clean_line = line.strip()
        if not clean_line:
            continue
        parts = clean_line.split(',')
        current_id = parts[0].strip()
        if current_id == id_can_tim:
            if len(parts) >= 3:
                parts[2] = " " + gia_moi
                found = True
        new_line = ",".join(parts) + "\n"
        new_lines.append(new_line)
    with open(output_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    if found:
        print("Đã cập nhật giá thành công")
    else:
        print("Không tìm thấy ID này trong file!")
except FileNotFoundError:
    print("Không tìm thấy file san_pham.txt.")