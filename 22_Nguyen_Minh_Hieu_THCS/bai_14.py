'''
Bài 14: Cho hai set A và B, viết chương trình tìm ra các phần tử thuộc A nhưng không
thuộc B, các phần tử thuộc B nhưng không thuộc A, và các phần tử có trong cả hai
set (giao, hiệu, hợp của hai set).
'''

my_set_A = {'0', '1', '2', '4', '6', '7','8', '10'}
my_set_B = {'1', '3', '5', '6', '7', '9', '10'}
print("Set A:", my_set_A)
print("Set_B:", my_set_B)
print("các phần tử thuộc A mà không thuộc B: ", my_set_A - my_set_B)
print("các phần tử thuộc set B mà không thuộc A là: ", my_set_B - my_set_A)
print("các phần tử có trong cả 2 Set là: ", my_set_A & my_set_B)