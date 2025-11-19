#Bài 4: Viết chương trình nhập vào n, tìm tất cả các số nguyên tố nhỏ hơn n 
n = int(input("Nhập vào n: "))

print(f"Các số nguyên tố nhỏ hơn {n} là: ", end=" ")

for i in range(2, n):
    SoNguyenTo = True
    for j in range(2, i):
        if i % j == 0:
            SoNguyenTo = False
            break
    if SoNguyenTo:
        print(i, end=" ")
