#Viết hàm kiem_tra_so_doi_xung(n) nhận vào một số nguyên dương n. Hàm sẽ trả về True nếu n là số đối xứng (khi đọc xuôi hay ngược đều giống nhau, ví dụ: 121,353) và False nếu không
def kiem_tra_so_doi_xung(n):
    str_n = str(n)
    return str_n[::-1]
n = int(input("nhập số nguyên dương n :"))
if kiem_tra_so_doi_xung(n):
    print(" TRUE",n)
else:
    print("FALSE",n)