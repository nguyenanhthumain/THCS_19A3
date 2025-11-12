# Bài 6

nam = int(input("Nhập một năm: "))

la_nam_nhuan = (nam % 400 == 0) or ((nam % 4 == 0) and (nam % 100 != 0))

print("Năm nhuận: ", la_nam_nhuan)