#Bài 1: Viết chương trình nhập vào một số kiểm tra xem số đó có phải số chính phương hay không ?

n = int(input("Nhập vào một số :"))
i = 0
while i <= n:
    if i*i == n:
        print(f"Số (n) là số chính phương")
        break
    i +=1
else:
    print(f"Số (n) không phải số chính phương")
