from du_lieu.danh_sach import sap_xep_tang_dan
from du_lieu.tu_dien import lay_gia_tri

ds = [4, 5, 1, 2]
td = {"ten": "Nhi", "tuoi": 18}

print("Danh sách:", sap_xep_tang_dan(ds))
print("Tên:", lay_gia_tri(td, "ten"))
