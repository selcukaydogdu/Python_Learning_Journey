liste = ["345", "sadas", "324a", "14", "kemal"]

for oge in liste:
    try:
        # Öğeyi tam sayıya çevirmeyi deniyoruz
        sayi = int(oge)
        # Eğer hata almazsak, bu sadece rakamlardan oluşuyordur
        print(sayi)
    except ValueError:
        # Eğer hata alırsak (içinde harf varsa), hiçbir şey yapmadan geçiyoruz
        pass