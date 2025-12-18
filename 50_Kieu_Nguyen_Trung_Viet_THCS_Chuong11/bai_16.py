chuoi = input("Nhập chuỗi: ")

tan_suat = {}

i = 0
while i < len(chuoi):
    ky_tu = chuoi[i]

    if ky_tu in tan_suat:
        tan_suat[ky_tu] = tan_suat[ky_tu] + 1
    else:
        tan_suat[ky_tu] = 1

    i = i + 1

print(tan_suat)
