Kelime = "ProgramlamaÖdeviİleriSeviyeVeriYapılarıveObjeleripynb"
Frekans = {}
for i in Kelime:
    if (i in Frekans):
        Frekans[i] += 1
    else:
        Frekans[i] = 1
for harf, sayı in Frekans.items():
    print("{} kelimesi {}  defa geçiyor....".format(harf, sayı))
