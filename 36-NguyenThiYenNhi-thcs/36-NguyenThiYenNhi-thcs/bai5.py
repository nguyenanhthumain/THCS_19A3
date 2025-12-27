def kiem_tra_so_doi_xung(n):
    s = str(n)
    return s == s[::-1]
n = int(input("nhập vào số nguyên dương n:"))
print("n có là số đối xứng ko:",kiem_tra_so_doi_xung(n))