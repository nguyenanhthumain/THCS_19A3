#Bài 6: Viết chương trình tính tổng các số chẵn và tổng các số lẻ trong một danh sách.
n = int(input("Nhập số phần tử: "))

a = []
for i in range(n):
    x = int(input())
    a = a + [x]  

tong_chan = 0
tong_le = 0

for i in range(n):
    if a[i] % 2 == 0:
        tong_chan = tong_chan + a[i]
    else:
        tong_le = tong_le + a[i]

print("Tổng các số chẵn:", tong_chan)
print("Tổng các số lẻ:", tong_le)
