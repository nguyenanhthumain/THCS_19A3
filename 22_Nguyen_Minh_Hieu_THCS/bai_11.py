'''
Bài 11: Viết chương trình kiểm tra xem một ma trận có phải là ma trận đối xứng hay
không.
'''

n = int(input("Nhập độ dài list: "))
my_list = []

for i in range(n):
    m_phu = []
    for j in range( n):
        m_phu.append(int(input("Nhập: ")))
    my_list.append(m_phu)
check_doi_xung = True

for i in range(n):
    for j in range(i + 1, n):
        if(my_list[i][j] != my_list[j][i]):
            check_doi_xung = False
            break

if(check_doi_xung):
    print("Ma trận đối xứng!")
else:
    print("Ma trận không đói xứng!")

