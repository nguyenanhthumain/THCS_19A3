# thu_vien_chung/xu_ly_so.py

def kiem_tra_so_nguyen_to(so):
    if so < 2:
        return False
    for i in range(2, int(so ** 0.5) + 1):
        if so % i == 0:
            return False
    return True
# du_an_chinh/kiem_tra.py

import sys
import os

# Lấy đường dẫn tuyệt đối tới thư mục thu_vien_chung
thu_vien_chung_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "thu_vien_chung")
)

# Thêm vào sys.path
sys.path.append(thu_vien_chung_path)

# Import module
import xu_ly_so

# Gọi hàm kiểm tra số nguyên tố
so = 17
if xu_ly_so.kiem_tra_so_nguyen_to(so):
    print(f"{so} là số nguyên tố")
else:
    print(f"{so} không phải là số nguyên tố")
