print(""" 
****************
EBOB Bulma Programı
****************
""")

def ebob_bul(sayi1, sayi2):
    # Önce küçük olan sayıyı bulalım ki döngü gereksiz uzamasın
    if sayi1 > sayi2:
        kucuk_sayi = sayi2
    else:
        kucuk_sayi = sayi1

    ebob = 1
    for i in range(kucuk_sayi, 0, -1):  # Küçük sayıdan başlayarak 1'e doğru geri git
        if (sayi1 % i == 0) and (sayi2 % i == 0):
            ebob = i
            break  # En büyüğü bulduğumuz an döngüden çıkıyoruz
    return ebob


# Kullanıcıdan girdi alalım
s1 = int(input("Birinci sayıyı giriniz: "))
s2 = int(input("İkinci sayıyı giriniz: "))

print(f"EBOB({s1}, {s2}) = {ebob_bul(s1, s2)}")
# %%
