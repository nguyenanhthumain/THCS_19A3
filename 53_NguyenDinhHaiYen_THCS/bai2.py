a = int(input("nhập vào số thứ nhất: "))
b = int(input("nhập vào số thứ hai: "))
while a != b:
    if a > b:
        a = a - b
    else :
        b = b - a
print(f"ước chung lớn nhất của {a}và {b} là: ",a) 