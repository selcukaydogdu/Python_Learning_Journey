def ucgen_mi(demet):
    a, b, c = demet
    # Üçgen eşitsizliği kuralını kontrol ediyoruz
    if (abs(b - c) < a < b + c) and (abs(a - c) < b < a + c) and (abs(a - b) < c < a + b):
        return True
    return False

# Verilen liste
liste = [(3, 4, 5), (6, 8, 10), (3, 10, 7)]

# filter() fonksiyonu ile sadece True dönenleri (üçgenleri) ayıklıyoruz
# filter() bir obje döner, bu yüzden sonucu list() ile listeye çeviriyoruz
ucgen_olanlar = list(filter(ucgen_mi, liste))

print(ucgen_olanlar)