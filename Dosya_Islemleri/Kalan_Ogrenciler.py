def not_hesapla(satır):
    satır = satır.strip()
    if not satır:
        return None

    liste = satır.split(",")
    isim = liste[0]
    not1 = int(liste[1])
    not2 = int(liste[2])
    not3 = int(liste[3])

    son_not = not1 * (3 / 10) + not2 * (3 / 10) + not3 * (4 / 10)

    if (son_not >= 90):
        harf = "AA"
    elif (son_not >= 85):
        harf = "BA"
    elif (son_not >= 80):
        harf = "BB"
    elif (son_not >= 75):
        harf = "CB"
    elif (son_not >= 70):
        harf = "CC"
    elif (son_not >= 65):
        harf = "DC"
    elif (son_not >= 60):
        harf = "DD"
    elif (son_not >= 55):
        harf = "FD"
    else:
        harf = "FF"

    return isim + " --------------> " + harf + "\n"


# FF olanları ve tüm listeyi tutacak sepetler
tum_notlar = []
kalanlar_listesi = []

# 1. Dosyayı OKUMA modunda açıyoruz ("r")
with open("dosya.txt", "r", encoding="utf-8") as file:
    for satır in file:
        sonuc = not_hesapla(satır)
        if sonuc:  # Eğer satır boş değilse
            tum_notlar.append(sonuc)
            # Eğer sonucun içinde "FF" geçiyorsa kalanlar listesine ekle
            if "FF" in sonuc:
                kalanlar_listesi.append(sonuc)

# 2. Tüm notları ana dosyaya yazalım
with open("notlar.txt", "w", encoding="utf-8") as file_all:
    file_all.writelines(tum_notlar)

# 3. Sadece FF olanları ayrı dosyaya yazalım
with open("kalanlar.txt", "w", encoding="utf-8") as file_kalanlar:
    file_kalanlar.writelines(kalanlar_listesi)

print("İşlem tamamlandı! 'kalanlar.txt' dosyasını kontrol edebilirsiniz.")