def luy_thua(co_so,so_mu):
    return co_so ** so_mu
def can_bac_hai(so):
    if so < 0 :
        raise ValueError("không thể lấy căn bậc 2 của số âm")
    return so ** 0.5