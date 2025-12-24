def sap_xep_tang_dan(danh_sach):
    return sorted(danh_sach)
def lay_gia_tri(tu_dien, khoa):
    return tu_dien.get(khoa)
    from du_lieu.danh_sach import sap_xep_tang_dan
    from du_lieu.tu_dien import lay_gia_tri

# Danh sách số
ds = [5, 2, 9, 1, 7]
ds_sap_xep = sap_xep_tang_dan(ds)
print("Danh sách sau khi sắp xếp:", ds_sap_xep)

# Từ điển
thong_tin = {
    "ten": "An",
    "tuoi": 16,
    "lop": "10A1"
}

gia_tri = lay_gia_tri(thong_tin, "tuoi")                   #kết quả: Danh sách sau khi sắp xếp: [1, 2, 5, 7, 9]
print("Giá trị lấy từ từ điển:", gia_tri)                           #Giá trị lấy từ từ điển: 16
