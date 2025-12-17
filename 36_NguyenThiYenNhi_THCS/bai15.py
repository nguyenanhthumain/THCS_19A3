n = int(input("Số phần tử: "))
a = []
for i in range(n):
    a.append(int(input()))
t = tuple(a)
chan = []
le = []
tong_chan = 0
tong_le = 0
for x in t:
    if x % 2 == 0:
        chan.append(x)
        tong_chan += x
    else:
        le.append(x)
        tong_le += x
print("Tuple chẵn:", tuple(chan))
print("Tổng chẵn:", tong_chan)
print("Tuple lẻ:", tuple(le))
print("Tổng lẻ:", tong_le)