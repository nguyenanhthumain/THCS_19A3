oidoioi = (1,2,3,4,5)
chan = ()
le = ()
for i in oidoioi:
    if i % 2 == 0:
        chan += (i,)
    else:
        le += (i,)
print("SL Các số chẵn trong tuple:", len(chan))
print("SL Các số lẻ trong tuple:", len(le))