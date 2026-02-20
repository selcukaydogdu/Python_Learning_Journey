with open("şiir.txt", "r", encoding="utf-8") as file:
    # Her satırı oku, başındaki boşluğu sil ve listeye at
    satirlar = [satir.lstrip() for satir in file.readlines()]

# Temizlenmiş satırları birleştirip yazdıralım
yeni_metin = "".join(satirlar)
print(yeni_metin)

with open("şiir.txt", "r", encoding="utf-8") as file:
    mesaj = ""
    for satir in file:
        # Önce satırın başındaki ve sonundaki boşlukları temizle
        temiz_satir = satir.strip()

        # Eğer satır boş değilse (bazı şiirlerde boşluklu paragraflar olabilir)
        if temiz_satir:
            # Temizlenmiş satırın ilk harfini mesaja ekle
            mesaj += temiz_satir[0]

print("Gizli Mesaj:", mesaj)