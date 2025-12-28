file_nguon = "nguon.dat"
file_dich = "ban_sao.dat"

with open(file_nguon, "rb") as f_nguon:
    with open(file_dich, "wb") as f_dich:
        while True:
            du_lieu = f_nguon.read(1024)

            if not du_lieu:
                break

            f_dich.write(du_lieu)