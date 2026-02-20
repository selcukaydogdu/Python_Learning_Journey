def ciftsayi(a) :
    if (a % 2 == 0) :
        return a
    else :
        raise ValueError("Tek Sayı Hatası")

for a in range(1,11) :
    try :
        print(ciftsayi(a))
    except ValueError :
        pass

