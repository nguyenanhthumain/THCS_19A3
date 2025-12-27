def luy_thua (co_so, so_mu):
    return co_so ** so_mu
def can_bac_hai(so):
    if so < 0:
        raise ValueError("khong the ay can bac hai cua so am")
    return so ** 0.5