a = [1, 2, 2, 3, 4, 4, 5, 6, 7, 7, 9, 8, 8, 10]
tc = 0
tl = 0
for i in range(len(a)):
    if(a[i] % 2 == 0):
        tc += a[i]
    else:
        tl += a[i]
print("Tổng chẵn:", tc)
print("Tổng lẻ:", tl)