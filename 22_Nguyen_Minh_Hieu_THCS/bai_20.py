'''
Bài 20: Viết chương trình lọc ra các cặp key-value từ dictionary thỏa mãn một điều
kiện cho trước (ví dụ: giá trị lớn hơn 50).
'''
my_dict = {
    20 : 7,
    3 : 12,
    46: 78,
    74 : 51,
    4 : 11,
    14 : 21,
    6 : 53,
    18 : 36,
    12 : 24,
    52 : 23,
    55 : 54
}
loc_key_value = {}

for i in my_dict:
    if(i >= 50 and my_dict[i] >= 50):
        loc_key_value[i] = my_dict[i]

print(loc_key_value)
