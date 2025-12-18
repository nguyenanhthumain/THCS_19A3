'''
Bài 10: Viết chương trình tìm hàng có tổng các phần tử lớn nhất trong ma trận.
'''
n = int(input("Nhập độ lớn của matrix: "))


Matrix = []
lon_nhat = 0
save = 0
for i in range(n):
    mang_phu = []
    for j in range(n):
        a = int(input("Nhập phần tử cảu Matrix: "))
        mang_phu.append(a)
        save += a
    Matrix.append(mang_phu)
if(save > lon_nhat):
        lon_nhat = save
        save = 0
print("Hàng có giá trị lớn nhất là: ",lon_nhat)