
hang = int(input("Nhập số hàng của ma trận: "))
cot = int(input("Nhập số cột của ma trận: "))

# Kiểm tra ma trận vuông
if hang != cot:
    print("Ma trận không phải ma trận vuông => không phải ma trận đơn vị")
else:
    n = hang
    A = []

    # Nhập ma trận
    print("Nhập các phần tử của ma trận:")
    for i in range(n):
        hang = []
        for j in range(n):
            value = int(input(f"A[{i}][{j}] = "))
            hang.append(value)
        A.append(hang)

    # Kiểm tra ma trận đơn vị
    don_vi = True
    for i in range(n):
        for j in range(n):
            if i == j:
                if A[i][j] != 1:
                    don_vi = False
            else:
                if A[i][j] != 0:
                    don_vi = False

    # Kết luận
    if don_vi:
        print("Ma trận là ma trận đơn vị")
    else:
        print("Ma trận KHÔNG phải ma trận đơn vị")
