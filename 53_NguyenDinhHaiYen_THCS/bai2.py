with open("vanban.txt","r",encoding="utf-8") as f :
    noi_dung = f.read()

# tách từ
danh_sach_tu = noi_dung.split()
# tạo từ điển lưu trữ tần suất
tan_suat = {}
for tu in danh_sach_tu:
    tu = tu.lower().strip(",.")
    if tu in tan_suat:
        tan_suat[tu] +=1
    else:
        tan_suat[tu] = 1
print("Tấn suấ xuấy hiện của các từ : ")
for tu, so_lan in tan_suat.items():
    print(f"từ '{tu}' xuất hiện { so_lan} lần" )