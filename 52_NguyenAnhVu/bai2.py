#Bài 2: Viết chương trình nhập vào 2 số bất kì, tìm ước chung lớn nhất của 2 số đó ?

a = int(input("Nhập vào số thứ nhất:"))
c = int(input("Nhập vào số thứ hai:"))

while a != c:
    if a > c:
        a = a - c
    else:
        c = c - a
print(f"Ước chung lớn nhất {a}và{c} là:",a)