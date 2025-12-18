'''
Bài 1: Viết chương trình nhập vào một chuỗi và đếm số lượng ký tự chữ cái, chữ số
và ký tự đặc biệt trong chuỗi đó
'''

strg = input("Nhập chuỗi ký tự (chữ cái và số): ")

chu_cai = 0
chu_so = 0
ky_tu = 0

for i in strg:
    if(i.isalpha()):
       chu_cai += 1 
    elif(i.isdigit()):
        chu_so += 1
    else:
        ky_tu += 1
print(f"Chuỗi có {chu_cai} chữ cái,\n Có {chu_so} chữ số,\n {ky_tu} ký tự.")