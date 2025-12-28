from du_lieu.danh_sach import sap_xep_tang_dan
from du_lieu.tu_dien import lay_gia_tri

# Danh sách cần sắp xếp
danh_sach_so = [8, 3, 1, 6, 5]
ket_qua = sap_xep_tang_dan(danh_sach_so)
print("Danh sách sau khi sắp xếp:", ket_qua)

# Từ điển để lấy giá trị
thong_tin = {
    "ten": "An",
    "tuoi": 18,
    "lop": "12A1"
}

gia_tri = lay_gia_tri(thong_tin, "tuoi")
print("Giá trị của khóa 'tuoi':", gia_tri)
