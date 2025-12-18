'''
Bài 16: Viết chương trình đếm tần suất xuất hiện của mỗi ký tự trong một chuỗi và
lưu vào dictionary.
'''

my_list = [2, 3, 4, 5, 7, 8, 9, 0, 2, 4, 6, 7, 4, 3]

my_dict = {}

n = int(input("Nhập giá trị cần kiểm tra: "))

count = 0
for i in my_list:
    if(i == n):
        count = count + 1
        my_dict.update({n : count})
    
print(f"Phần tử {n} xuất hiện {count} lần")
print(my_dict)