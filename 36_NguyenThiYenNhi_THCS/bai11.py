n = int(input("Nhập bậc ma trận: "))
a = []
for i in range(n):
    row = []
    for j in range(n):
        row.append(int(input(f"a[{i}][{j}] = ")))
    a.append(row)
doi_xung = True
for i in range(n):
    for j in range(i + 1, n):
        if a[i][j] != a[j][i]:
            doi_xung = False
if doi_xung:
    print("Ma trận đối xứng")
else:
    print("Ma trận KHÔNG đối xứng")
