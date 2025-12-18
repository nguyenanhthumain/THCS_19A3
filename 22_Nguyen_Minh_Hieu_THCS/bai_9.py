'''
Bài 9: Viết chương trình tính tổng các phần tử trên đường chéo phụ của ma trận vuông.
'''

n = int(input("Nhập độ lớn matrix: "))
L = []
tong = 0
for x in range(n):
    mang_phu = []
    
    for y in range(n): 
        mang_phu.append(int(input(f"Nhập phần tử cho ma trận: ")))
    L.append(mang_phu)
for x in range(n):
    tong += L[n - x - 1][x]
print(f"Tổng các phần tử trên đường chéo phụ là: ", tong)