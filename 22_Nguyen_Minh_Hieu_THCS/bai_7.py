'''
Bài 7: Viết chương trình tìm ra tất cả các cặp số trong danh sách có tổng bằng một
giá trị cho trước.
'''

n = int(input("Nhập độ dài list: "))
my_list = []

for i in range(1, n + 1):
    my_list.append(int(input("Nhập: ")))
t = int(input("Nhập một giá trị tổng: "))


for i in my_list:
    for j in my_list:
        if(i + j == t):
            print(f"Có: {i} + {j} = {t}")

        