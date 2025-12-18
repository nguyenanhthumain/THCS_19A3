'''
Bài 13: Viết chương trình kiểm tra xem một ma trận vuông có phải ma trận đơn vị
không (phải kiểm tra ma trận nhập vào có phải ma trận vuông không)
'''

n = int(input("Nhập n: "))
l = int(input("Nhập l: "))
my_list = []

if(n == l):
    for i in range(n):
        m_phu = []
        for j in range( l):
            m_phu.append(int(input("Nhập: ")))
        my_list.append(m_phu)

    check = True

    for i in range(n):
        for j in range(i + 1, n):
            if((i == j and my_list[i][j] != 1) or (i != j and my_list[i][j] != 0)):
                check = False
                break
else:
    print("Không phải là ma trận vuông")
if(check):
    print("là matrix đơn vị")
else:
    print("Không phải là ma trận đơn vị")