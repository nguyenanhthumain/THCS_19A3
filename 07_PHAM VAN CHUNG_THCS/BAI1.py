def chuyen_doi_nhiet_do(do_c):
    do_f = (9 * do_c / 5) + 32
    return do_f
c = int(input("Nhập Nhiệt Độ C : "))
print("Nhiệt Độ F là : ", chuyen_doi_nhiet_do(c))