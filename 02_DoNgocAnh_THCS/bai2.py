with open("baidoc.txt", "r", encoding="utf-8") as f:
    noi_dung = f.read()

danh_sach_tu = noi_dung.split()

tan_suat = {}

for tu in danh_sach_tu:
    tu = tu.lower().strip(",.")  
    if tu in tan_suat:
        tan_suat[tu] += 1 
    else:
        tan_suat[tu] = 1

print("Tần suất xuất hiện của các từ:")
for tu, so_lan in tan_suat.items():
    print(f"Từ '{tu}' xuất hiện {so_lan} lần")