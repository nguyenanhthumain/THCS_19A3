s = input("Nhập chuỗi: ")
n = int(input("Nhập n: "))

tu = ""
i = 0

while i < len(s):
    if s[i] != ' ':
        tu = tu + s[i]
    else:
        if len(tu) > n:
            print(tu)
        tu = ""
    i += 1

# kiểm tra từ cuối cùng
if len(tu) > n:
    print(tu)
