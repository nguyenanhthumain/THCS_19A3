'''
Bài 3: Viết chương trình xóa tất cả các khoảng trắng thừa trong một chuỗi (chỉ giữ
lại 1 khoảng trắng giữa các từ)
'''
strg = input()
strg_1 = ""

for i in strg:
    if(i != " "):
        strg_1 += i
    if(i == " " and len(strg_1) > 0):
        if(strg_1[-1] != " "):
            strg_1 += i

print(strg_1)