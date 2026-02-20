def mukemmel_mi(sayi):
    if sayi < 2:
        return False

    toplam = 0
    # 1'den başlayarak sayının kendisine kadar olan bölenleri buluyoruz
    for i in range(1, sayi):
        if sayi % i == 0:
            toplam += i

    # Eğer bölenlerin toplamı sayıya eşitse True döner
    return toplam == sayi


# 1'den 1000'e kadar olan sayıları kontrol edelim
print("1 ile 1000 arasındaki mükemmel sayılar:")
for x in range(1, 1001):
    if mukemmel_mi(x):
        print(x)