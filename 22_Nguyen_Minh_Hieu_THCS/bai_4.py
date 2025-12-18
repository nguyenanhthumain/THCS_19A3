'''
Bài 4: Viết chương trình tìm giá trị lớn thứ hai trong một danh sách các số nguyên.
'''

n = int(input("Nhập độ dài list: "))
my_list = []

for i in range(1, n + 1):
  my_list.append(int(input("Nhập: ")))

maxA = maxB = None

for x in my_list:
    if(maxA is None or x > maxA):
        if(x != maxA):
            maxB = maxA
            
        maxA = x
    elif(x != maxA and (maxB is None or x > maxB)):
        maxB = x

print("Giá trị lớn thứ hai là:", maxB)