def kiem_tra_va_in_so_nguyen_to_lon(n):
    ket_qua_n = la_so_nguyen_to(n)
    print(f"\nBài 15:")
    print(f"- Số {n} có phải là số nguyên tố không? {ket_qua_n}")
    A = 100
    B = 500
    so_nguyen_to_lon_list = []
    for i in range(A, B + 1):
        if la_so_nguyen_to(i):
            so_nguyen_to_lon_list.append(i)
    print(f"- Các số nguyên tố trong khoảng [{A}, {B}] (Tổng cộng {len(so_nguyen_to_lon_list)} số):")
    in_limit = 20 
    output_string = ", ".join(map(str, so_nguyen_to_lon_list[:in_limit]))
    if len(so_nguyen_to_lon_list) > in_limit:
        output_string += ", ..."
        print(f"  {output_string}")
    return ket_qua_n