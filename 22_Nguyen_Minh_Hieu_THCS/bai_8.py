'''
Bài 8: Viết chương trình dịch chuyển các phần tử của list sang phải k vị trí (k do
người dùng nhập).
'''

n = int(input("Nhập độ dài list: "))
my_list = []

for i in range(1, n + 1):
  my_list.append(int(input("Nhập: ")))

k = int(input("Nhập một giá trị k: "))
print("list trước", my_list)

for i in range(my_list):
    if(i != 0):
        my_list[i - k] = my_list[i]
for i in range(k):
    my_list.append(0)
for i in range(len(my_list)):
    print(my_list[i])
       
print("List sau:", my_list)