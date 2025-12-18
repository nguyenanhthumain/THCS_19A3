'''
Bài 18: Viết chương trình đảo ngược dictionary (key thành value và ngược lại), giả
sử các value là duy nhất.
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
value_list = list(my_dict.values())
print(value_list)
swap_keys_values = {}
for i in range(len(key_list)):
    swap_keys_values[value_list[i]] = key_list[i]
print(swap_keys_values)