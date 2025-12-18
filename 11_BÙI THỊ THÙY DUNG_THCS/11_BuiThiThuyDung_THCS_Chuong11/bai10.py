m, n = map(int, input().split())
a = []
for i in range(m):
    a.append(list(map(int, input().split())))
max_sum = None
index = 0
for i in range(m):
    s = 0
    for x in a[i]:
        s += x
    if max_sum is None or s > max_sum:
        max_sum = s
        index = i
print("Hàng có tổng lớn nhất:", index)