'''
Bài 19: Viết chương trình nhóm các sinh viên theo điểm số từ một dictionary có dạng
{'tên': điểm} thành {'điểm': [danh sách tên]}.
'''

my_dict = {
    "NMH" : 8,
    "TTL" : 9,
    "NTL" : 8,
    "NTT" : 9,
    "TVG" : 7,
    "NKP" : 7
}

may_th_beo = {}

for ten in my_dict:
    diem = my_dict[ten]
    if diem in may_th_beo:  may_th_beo[diem].append(ten)
    else:   may_th_beo[diem] = [ten]
print(may_th_beo)