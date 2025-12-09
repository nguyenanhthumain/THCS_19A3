def kiem_tra_so_doi_xung(n):
    # Chuyển số thành chuỗi để kiểm tra đối xứng
    n_str = str(n)
    return n_str == n_str[::-1]

# VD
print(kiem_tra_so_doi_xung(121))  # True
print(kiem_tra_so_doi_xung(353))  # True
print(kiem_tra_so_doi_xung(123))  # False
