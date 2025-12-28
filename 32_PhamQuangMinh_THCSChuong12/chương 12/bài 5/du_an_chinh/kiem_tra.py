import sys
import os

thu_vien_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "thu_vien_chung")
)

sys.path.append(thu_vien_path)

import xu_ly_so

so_can_kiem_tra = 17

if xu_ly_so.kiemtrasonguyento(so_can_kiem_tra):
    print(so_can_kiem_tra, "là số nguyên tố")
else:
    print(so_can_kiem_tra, "không phải là số nguyên tố")
