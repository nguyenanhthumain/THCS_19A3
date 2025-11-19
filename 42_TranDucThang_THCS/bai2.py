'''Bài 2: Viết chương trình nhập vào 2 số bất kì, tìm ước chung lớn nhất của 2 số đó '''
a = int(input("Nhập vào số thứ nhất: ")) #12
b = int(input("Nhập vào số thứ hai: ")) #18

while a != b:
    if a > b :
        a = a - b 
    else :
        b = b - a 
print(f"ước chung lớn nhất của {a} và {b} là:",a)
