def kiem_tra_so_doi_xung(n):
    n_str = str(n)
    if n_str == n_str[::-1]:
        return True
    else:
        return False

n = input("Nhập số cần kiểm tra đối xứng: ")

if kiem_tra_so_doi_xung(n):
    print(n, "là số đối xứng.")
else:
    print(n, "không phải số đối xứng.")
