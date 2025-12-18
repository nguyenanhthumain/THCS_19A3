a = "Pham Van Chung Dat Giai Thuong 1"
a += " "
n = int(input("Nhập số nguyên n: "))
nho = ""
for i in a:
    nho += i
    if(i == " "):
        if(len(nho) > n + 1):
            print(nho)
            nho = ""
        else: nho = ""