n = int(input("Nhập số phần tử của tuple: "))

t = ()
i = 0
while i < n:
    x = int(input("Nhập số: "))
    t = t + (x,)
    i = i + 1

tuple_chan = ()
tuple_le = ()

tong_chan = 0
tong_le = 0

i = 0
while i < n:
    if t[i] % 2 == 0:
        tuple_chan = tuple_chan + (t[i],)
        tong_chan = tong_chan + t[i]
    else:
        tuple_le = tuple_le + (t[i],)
        tong_le = tong_le + t[i]
    i = i + 1

print("Tuple ban đầu:", t)
print("Tuple chẵn:", tuple_chan)
print("Tổng các số chẵn:", tong_chan)
print("Tuple lẻ:", tuple_le)
print("Tổng các số lẻ:", tong_le)
