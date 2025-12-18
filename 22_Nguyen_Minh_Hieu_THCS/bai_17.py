'''
Bài 17: Viết chương trình tìm key có giá trị lớn nhất trong một dictionary chứa các
cặp key-value là số.
'''

my_dict = {
    20 : 7,
    3 : 12,
    4 : 11,
    14 : 21,
    18 : 36,
    12 : 24
}
key_list = list(my_dict.keys())
print(key_list)
key_max = 0
for i in key_list:
    if(i > key_max):
        key_max = i
print(key_max)