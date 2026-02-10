def kiem_tra_so_doi_xung(n):
    return str(n) == str(n)[::-1]
n = int(input("Nhập số cần kiểm tra: "))
print("Số đối xứng?", kiem_tra_so_doi_xung(n))