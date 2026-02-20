isimler = ["Kerim", "Tarık", "Ezgi", "Kemal", "İlkay", "Şükran", "Merve"]
soyisimler = ["Yılmaz", "Öztürk", "Dağdeviren", "Atatürk", "Dikmen", "Kaya", "Polat"]

# 1. Listeleri zip ile eşleştirip bir liste haline getirelim
# Çıktı şöyle olacak: [("Kerim", "Yılmaz"), ("Tarık", "Öztürk"), ...]
birlesik_liste = list(zip(isimler, soyisimler))

# 2. Listeyi isimlere (ilk elemana) göre alfabetik sıralayalım
birlesik_liste.sort()

# 3. Ekrana düzgün bir formatta yazdıralım
print("--- İsimlere Göre Sıralı Liste ---")
for isim, soyisim in birlesik_liste:
    print(f"{isim} {soyisim}")