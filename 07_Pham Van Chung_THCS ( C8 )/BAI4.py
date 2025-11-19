nho = 0
n = int(input())
for i in range(2,n):
    for y in range(2, i):
        if(i%y == 0):
            nho += 1
    if(nho == 0):
        print(i)
    else:
        nho = 0