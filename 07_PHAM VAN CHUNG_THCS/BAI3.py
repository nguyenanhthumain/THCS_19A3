a = "                      Đây   là   một    chuỗi  có nhiều    khoảng trắng       oidoioi"
b = ""
for i in a:
    if(i != " "):
        b += i
    if(i == " " and len(b) > 0):
        if(b[len(b) - 1] != " "):
            b += i
print(b)
