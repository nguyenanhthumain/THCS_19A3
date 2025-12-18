'''
Bài 12: Viết chương trình nhân hai ma trận với nhau (nếu phép nhân khả thi).
'''

A = [[1, 2],
     [4, 5],
     [7, 8]]
B = [[1, 2, 3],
     [4, 5, 6]]

Tich_AB = [[0, 0, 0],
           [0, 0, 0],
           [0, 0, 0]]
for i in range(len(A)):
    for j in range(len(B[0])):
        for k in range(len(B)):
            Tich_AB[i][j] += A[i][k] * B[k][j]

for h in Tich_AB:
    print(h)
    