chuoi = input("Nhập chuỗi: ")
n = int(input("Nhập n: "))

tu = ""
print("Các từ có độ dài lớn hơn", n, "là:" ,tu)

for ky_tu in chuoi:
    if ky_tu != ' ':
        tu = tu + ky_tu
    else:
        if len(tu) > n:
            print(tu)
        tu = ""

if len(tu) > n:
    print(tu)
