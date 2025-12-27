import du_lieu.tu_dien as l # lay gia tri
import du_lieu.danh_sach as s #sap xep

so = [9,3,5,1,3,7]
du_lieu = {
    "ten":"NgocAnh",
    "tuoi":19
}
sap_xep = s.sap_xep_tang_dan(so)
lay = l.gia_tri(du_lieu,"tuoi")

print("sap xep theo du lieu tang dan la:",sap_xep)
print("lay du lieu tu tu khoa: ",lay)

