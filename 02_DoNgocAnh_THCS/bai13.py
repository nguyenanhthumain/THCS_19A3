
m = int(input("Nhập số hàng: "))
n = int(input("Nhập số cột: "))

ma_tran = []
for i in range(m):
    dong = []
    for j in range(n):
        x = int(input(f"Nhập phần tử a[{i}][{j}]: "))
        dong = dong + [x]   
    ma_tran = ma_tran + [dong]

if m != n:
    print("Ma trận không phải ma trận vuông nên không thể là ma trận đơn vị")
else:
    la_don_vi = True
    for i in range(m):
        for j in range(n):
            if i == j:
                if ma_tran[i][j] != 1:
                    la_don_vi = False
            else:
                if ma_tran[i][j] != 0:
                    la_don_vi = False

    if la_don_vi:
        print("Ma trận là ma trận đơn vị")
    else:
        print("Ma trận không phải ma trận đơn vị")
