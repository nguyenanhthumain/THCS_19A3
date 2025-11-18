'''Bài 1: Viết chương trình nhập vào một số kiểm tra xem số đó có phải 
số chính phương  hay không? 
'''
import math
n = int(input("nhập vào 1 số: "))
i = 0
while i <= n:
    if i*i == n :
        print(f"số {n} là số chính phương")
        break
    i+=1
else:
    print(f"số {n} không phải số chính phương")


