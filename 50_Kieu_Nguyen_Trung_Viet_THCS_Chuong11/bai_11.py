n = int(input("Nhập kích thước ma trận n: "))

a = []
i = 0
while i < n:
    dong = []
    j = 0
    while j < n:
        x = int(input("Nhập phần tử: "))
        dong = dong + [x]
        j = j + 1
    a = a + [dong]
    i = i + 1

doi_xung = True

i = 0
while i < n:
    j = i + 1
    while j < n:
        if a[i][j] != a[j][i]:
            doi_xung = False
        j = j + 1
    i = i + 1

if doi_xung:
    print("Ma trận là ma trận đối xứng")
else:
    print("Ma trận KHÔNG phải là ma trận đối xứng")
