m = int(input("Nhập số dòng: "))
n = int(input("Nhập số cột: "))

# nếu không vuông thì kết luận ngay
if m != n:
    print("Ma trận không phải là ma trận đơn vị (không phải ma trận vuông)")
else:
    # nhập ma trận
    a = []
    i = 0
    while i < m:
        dong = []
        j = 0
        while j < n:
            x = int(input("Nhập phần tử: "))
            dong = dong + [x]
            j = j + 1
        a = a + [dong]
        i = i + 1

    la_don_vi = True

    i = 0
    while i < m:
        j = 0
        while j < n:
            if i == j:
                if a[i][j] != 1:
                    la_don_vi = False
            else:
                if a[i][j] != 0:
                    la_don_vi = False
            j = j + 1
        i = i + 1

    if la_don_vi:
        print("Ma trận là ma trận đơn vị")
    else:
        print("Ma trận không phải là ma trận đơn vị")
