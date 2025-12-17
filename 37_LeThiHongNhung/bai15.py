n = int(input("Nhap so phan tu: "))

# Nhap tuple ban dau
t = ()
for i in range(n):
    x = int(input())
    t = t + (x,)

# Tao tuple chan va le
tuple_chan = ()
tuple_le = ()

tong_chan = 0
tong_le = 0

for x in t:
    if x % 2 == 0:
        tuple_chan = tuple_chan + (x,)
        tong_chan = tong_chan + x
    else:
        tuple_le = tuple_le + (x,)
        tong_le = tong_le + x

# In ket qua
print("Tuple ban dau:", t)
print("Tuple chan:", tuple_chan)
print("Tong cac so chan:", tong_chan)
print("Tuple le:", tuple_le)
print("Tong cac so le:", tong_le)
