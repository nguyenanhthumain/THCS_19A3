'''
Bài 15: Viết chương trình nhận vào một tuple chứa các số nguyên, sau đó tạo ra hai
tuple mới: một tuple chứa các số chẵn và một tuple chứa các số lẻ từ tuple ban đầu,
đồng thời tính tổng các phần tử trong mỗi tuple mới.
'''

t = (1, 2, 3, 4, 5, 6, 7, 8, 9)

chan = ()
le = ()

for i in t:
    if i % 2 == 0:
        chan += (i,)
    else:
        le += (i,)
print(f" tuple chẵn: {chan}\n tuple: {le}")

print("Tổng phần tử trong tuple chẵn là:", sum(chan))

print("Tổng các phần tử trong tuple lẻ là:", sum(le))