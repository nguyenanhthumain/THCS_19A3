def chuyen_doi_nhiet_do(do_c):
    do_f = do_c * 1.8 + 32
    return do_f
do_c = float(input("nhập nhiệt độ c:"))
print("nhiệt độ tương ứng bằng độ f:",chuyen_doi_nhiet_do(do_c))