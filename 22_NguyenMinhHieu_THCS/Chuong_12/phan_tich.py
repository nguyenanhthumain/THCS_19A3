import du_lieu.danh_sach
import du_lieu.tu_dien

n = int(input("Nhập độ dài danh sách: "))

danh_sach = []
for i in range(n):
    danh_sach.append(int(input("Nhập phần tử cho danh sách (là số nguyên!): ")))
print(f"Danh sách trước đó:\n {danh_sach}")
danh_sach = du_lieu.danh_sach.sap_xep_tang_dan(danh_sach)
print(f"Danh sách sau khi sắp xếp:\n {danh_sach}")


poc = {
    "annihilape" : 1801,
    "mainan" : 312,
    "naganadel" : 2804,
    "zeraora" : 2807,
    "pansage" : 511,
    "volcanion" : 721
}

Value = (input("Nhập tên để lấy giá trị: ").lower())
if(Value not in poc):
    print("phần tử không tồn tại!")
else:
    gia_tri = du_lieu.tu_dien.lay_gia_tri(poc, Value)

    print(f"{Value} có giá trị là: {gia_tri}")