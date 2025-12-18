
n = int(input("Nhập số lượng phần tử trong tuple: "))
numbers = []
for i in range(n):
    x = int(input(f"Nhập phần tử thứ {i+1}: "))
    numbers.append(x)

tuple_ban_dau = tuple(numbers)
so_chan = []
so_le = []

for x in tuple_ban_dau:
    if x % 2 == 0:
        so_chan.append(x)
    else:
        so_le.append(x)

tuple_chan = tuple(so_chan)
tuple_le = tuple(so_le)
tong_chan = 0
for num in tuple_chan:
    tong_chan += num
tong_le = 0
for num in tuple_le:
    tong_le += num
print("\nTuple ban đầu:", tuple_ban_dau)
print("Tuple chứa số chẵn:", tuple_chan, "Tổng:", tong_chan)
print("Tuple chứa số lẻ:", tuple_le, "Tổng:", tong_le)
