#Bài 2: Viết chương trình tìm tất cả các từ xuất hiện trong một chuỗi có độ dài lớn hơn
#n (n nhập vào từ bàn phím).
s = input("Nhập chuỗi: ")
n = int(input("Nhập n: "))
tu = ""
for i in range(len(s)):
    if s[i] != " ":
        tu = tu + s[i]
    else:
        if len(tu) > n:
            print(tu)
        tu = ""
if len(tu) > n:
    print(tu)
