import random
oidoioi = open('Chuong 13/so_nguyen.txt', 'w', encoding='utf-8')
for i in range(100):
    a = random.randint(1, 1000)
    hehe = str(a)
    oidoioi.write(hehe + "\n")
oidoioi.close()