def nhan_ma_tran(A, B):
    m = len(A)
    n = len(A[0])
    k = len(B)
    p = len(B[0])
    if n != k:
        return "Lỗi: Không thể nhân hai ma trận do lệch kích thước!"
    C = []
    for i in range(m):
        hang_moi = []
        for j in range(p):
            hang_moi.append(0)
        C.append(hang_moi)
    for i in range(m):
        for j in range(p):
            tong_tich = 0
            for l in range(n):
                tong_tich += A[i][l] * B[l][j]
            C[i][j] = tong_tich
    return C
matrix_a = [[1, 2], [3, 4]]
matrix_b = [[5, 6], [7, 8]]
ket_qua = nhan_ma_tran(matrix_a, matrix_b)
print(ket_qua)