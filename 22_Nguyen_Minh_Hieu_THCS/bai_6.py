'''
Bài 6: Viết chương trình tính tổng các số chẵn và tổng các số lẻ trong một danh sách.
'''

n = int(input("Nhập độ dài list: "))
my_list = []

for i in range(1, n + 1):
  my_list.append(int(input("Nhập: ")))
tong_chan = 0
tong_le = 0
for i in my_list:
    if(i % 2 == 0):
        tong_chan += i
    
    if(i % 2 != 0):
        tong_le += i

print(my_list)
print(f"Tổng các số chẵn trong danh sách là: {tong_chan}\nTổng các số lẻ là: {tong_le}")