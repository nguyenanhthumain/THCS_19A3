n = int(input("Nhập bậc ma trận: "))
a = []
for i in range(n):
    row = []
    for j in range(n):
        row.append(int(input(f"a[{i}][{j}] = ")))
    a.append(row)
don_vi = True
for i in range(n):
    for j in range(n):
        if i == j and a[i][j] != 1:
            don_vi = False
        if i != j and a[i][j] != 0:
            don_vi = False
if don_vi:
    print("Ma trận đơn vị")
else:
    print("KHÔNG phải ma trận đơn vị")
