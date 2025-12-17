s = input("Nhap chuoi: ")

tan_suat = {}

for i in s:
    if i in tan_suat:
        tan_suat[i] = tan_suat[i] + 1
    else:
        tan_suat[i] = 1

print("Tan suat xuat hien cua moi ky tu:")
print(tan_suat)
