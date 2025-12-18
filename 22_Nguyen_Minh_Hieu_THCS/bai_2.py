'''
Bài 2: Viết chương trình tìm tất cả các từ xuất hiện trong một chuỗi có độ dài lớn hơn
n (n nhập vào từ bàn phím).
'''

strg = input("Nhập một chuỗi: ")
n = int(input("Nhập n: "))

chu = ""

for i in strg + " ":
    if(i != " "):
        chu += i

    else:
        do_dai = len(chu)

        if(n < int(do_dai)):
            print(f"Từ có độ dài loén hơn {n} là: {chu}")
        chu = ""