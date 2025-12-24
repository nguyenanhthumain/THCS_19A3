import math

def chu_vi_hinh_vuong(canh):
    return 4 * canh

def chu_vi_hinh_tron(ban_kinh):
    return 2 * math.pi * ban_kinh
    
    from hinh_hoc import chu_vi_hinh_vuong, chu_vi_hinh_tron

cv_hinh_vuong = chu_vi_hinh_vuong(5)
cv_hinh_tron = chu_vi_hinh_tron(3)

print("Chu vi hình vuông:", cv_hinh_vuong)
print("Chu vi hình tròn:", cv_hinh_tron)
#kết quả: Chu vi hình vuông: 20
        #Chu vi hình tròn: 18.84955592153876