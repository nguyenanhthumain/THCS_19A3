def dao_nguoc_chuoi(chuoi):
    return chuoi[::-1]
def dem_so_tu(chuoi):
    return len(chuoi.split())
    from chuoi_utility import dao_nguoc_chuoi


chuoi = "Hoc lap trinh Python"
ket_qua = dao_nguoc_chuoi(chuoi)

print("Chuỗi ban đầu:", chuoi)
print("Chuỗi sau khi đảo ngược:", ket_qua)         #kết quả: Chuỗi ban đầu: Hoc lap trinh Python
                                                            #Chuỗi sau khi đảo ngược: nohtyP hnirt pal coH
