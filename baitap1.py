def chuyen_doi_nhiet_do(do_c):
    do_f = (do_c * 9/5) + 32
    return do_f

nhiet_do_c = 30
print(f"{nhiet_do_c}°C = {chuyen_doi_nhiet_do(nhiet_do_c)}°F")