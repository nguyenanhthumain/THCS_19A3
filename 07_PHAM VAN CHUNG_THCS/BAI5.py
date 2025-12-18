a = [1, 2, 2, 3, 4, 4, 5, 6, 7, 7, 9, 8, 8, 10]
b = []
b.append(a[0])
#1, 2, 3, 4, 5, 7, 9, 8, 10
luu = ""
nho = 0
for i in range(1, len(a)):
    luu = a[i]
    for j in range(len(b)):
        if(b[j] == luu):
            nho = 1
            break
    if(nho == 0):
        b.append(luu)
    else: nho = 0
for i in range(len(b)):
    print(b[i])