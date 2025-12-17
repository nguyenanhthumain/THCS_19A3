a = input("Nhập chuỗi:")
b = int(input("Nhập n:"))
tu = ""
for k in a:
    if k != ' ':
        tu += k
    else:
        if len(tu) > b:
            print(tu)
        tu = ""
if len(tu) > b:
    print(tu)