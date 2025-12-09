def chuyen_doi_nhiet_do(do_c):
    do_f = do_c * 9/5 + 32
    return do_f

c = float(input("Nhập nhiệt độ (°C): "))
f = chuyen_doi_nhiet_do(c)
print(f"Nhiệt độ tương ứng: {f} °F")
