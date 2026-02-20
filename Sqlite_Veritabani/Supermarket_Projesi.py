import sqlite3

# Veritabanı bağlantısı
con = sqlite3.connect("market_envanter.db")
cursor = con.cursor()

def tablo_olustur():
    cursor.execute("""CREATE TABLE IF NOT EXISTS urunler (
        barkod INT PRIMARY KEY,  -- BURASI ÇOK ÖNEMLİ!
        isim TEXT, 
        kategori TEXT, 
        fiyat REAL, 
        stok_adedi INT)""")
    con.commit()

def urun_ekle(barkod, isim, kategori, fiyat, stok):
    # Eğer barkod zaten varsa o satırı günceller, yoksa yenisini ekler
    cursor.execute("INSERT OR REPLACE INTO urunler VALUES(?,?,?,?,?)", (barkod, isim, kategori, fiyat, stok))
    con.commit()
    print(f"{isim} sisteme kaydedildi/güncellendi.")


def urun_sorgula(isim):
    cursor.execute("SELECT * FROM urunler WHERE isim = ?", (isim,))
    urunler = cursor.fetchall()  # fetchone yerine fetchall (hepsini getir)

    if urunler:
        print(f"\n--- '{isim}' İçin Bulunan Sonuçlar ---")
        for urun in urunler:
            print(f"Barkod: {urun[0]} | Fiyat: {urun[3]} TL | Stok: {urun[4]} adet")
    else:
        print("Ürün bulunamadı.")

def fiyat_guncelle(barkod, yeni_fiyat):
    # UPDATE komutu ile var olan veriyi değiştiriyoruz
    cursor.execute("UPDATE urunler SET fiyat = ? WHERE barkod = ?", (yeni_fiyat, barkod))
    con.commit()
    print("Fiyat güncellendi.")

def envanter_degeri_hesapla():
    cursor.execute("SELECT SUM(fiyat * stok_adedi) FROM urunler")
    toplam_deger = cursor.fetchone()[0]

    # Eğer toplam_deger None değilse yazdır, None ise 0 kabul et
    if toplam_deger is not None:
        print(f"Marketin toplam stok değeri: {toplam_deger:.2f} TL")
    else:
        print("Market henüz boş, envanter değeri: 0.00 TL")


def urun_sil(barkod):
    """Veritabanından bir ürünü tamamen kaldırır."""
    cursor.execute("DELETE FROM urunler WHERE barkod = ?", (barkod,))
    con.commit()
    print(f"{barkod} barkodlu ürün sistemden tamamen silindi.")


def satis_yap(barkod, adet):
    """
    Belirtilen miktarda satış yapar ve stoğu günceller.
    Önce stok kontrolü yapar.
    """
    # 1. Önce mevcut stoğu kontrol edelim
    cursor.execute("SELECT isim, stok_adedi FROM urunler WHERE barkod = ?", (barkod,))
    urun = cursor.fetchone()

    if urun is None:
        print("Hata: Ürün bulunamadı!")
        return

    urun_ismi, mevcut_stok = urun

    if mevcut_stok >= adet:
        # 2. Stok yeterliyse güncelleme yapalım
        yeni_stok = mevcut_stok - adet
        cursor.execute("UPDATE urunler SET stok_adedi = ? WHERE barkod = ?", (yeni_stok, barkod))
        con.commit()
        print(f"Satış Başarılı! {urun_ismi} ürününden {adet} adet satıldı. Kalan stok: {yeni_stok}")
    else:
        print(f"Hata: Yetersiz stok! Mevcut stok: {mevcut_stok}")


def kritik_stok_listele(limit=5):
    """Stok seviyesi belirlenen limitin altına düşen ürünleri gösterir."""
    cursor.execute("SELECT * FROM urunler WHERE stok_adedi <= ?", (limit,))
    liste = cursor.fetchall()

    if not liste:
        print(f"Stokları {limit} altına düşen ürün bulunmuyor.")
    else:
        print(f"\n--- KRİTİK STOK UYARISI (Sınır: {limit}) ---")
        for urun in liste:
            print(f"Ürün: {urun[1]} | Mevcut Stok: {urun[4]}")

def tum_urunleri_goster():
    cursor.execute("SELECT * FROM urunler")
    butun_urunler = cursor.fetchall()  # Tablodaki tüm satırları bir liste olarak çeker

    if not butun_urunler:
        print("Veritabanı şu an boş.")
    else:
        print("\n--- MARKET ENVANTERİ (TÜM LİSTE) ---")
        # Tablo başlıklarını daha şık görmek için:
        print(f"{'Barkod':<10} {'Ürün İsmi':<15} {'Kategori':<15} {'Fiyat':<10} {'Stok':<5}")
        print("-" * 60)

        for urun in butun_urunler:
            # u[0]=barkod, u[1]=isim, u[2]=kategori, u[3]=fiyat, u[4]=stok
            print(f"{urun[0]:<10} {urun[1]:<15} {urun[2]:<15} {urun[3]:<10.2f} {urun[4]:<5}")

# Uygulama Testi
tablo_olustur()
# urun_ekle(1001, "Süt", "Süt Ürünleri", 25.50, 100)
# urun_ekle(1002, "Ekmek", "Unlu Mamul", 10.00, 200)



urun_ekle(1002, "Ekmek", "Unlu Mamul", 10.00, 300)
urun_ekle(1001, "Süt", "Süt Ürünleri", 25.50, 200)
urun_ekle(1003, "Ekmek", "Unlu Mamul", 10.00, 400)

urun_sorgula("Ekmek")
envanter_degeri_hesapla()
tum_urunleri_goster()