f = open('Chuong 13/vanban.txt', 'r', encoding='utf-8')
hehe = f.read()
oidoioi = list(hehe.split())
A = {}
for i in oidoioi:
    A.update({i: oidoioi.count(i)})
Tu = list(A.keys())
SL = list(A.values())
for i in range(len(Tu)):
    print(Tu[i], " Xuất Hiện : ", SL[i], " Lần")
f.close()