import sqlite3

# Veritabanı bağlantısı
con = sqlite3.connect("muzik_arsivi.db")
cursor = con.cursor()


def tablo_olustur():
    cursor.execute("""CREATE TABLE IF NOT EXISTS sarkilar
                      (
                          isim
                          TEXT,
                          sanatci
                          TEXT,
                          album
                          TEXT,
                          produksiyon
                          TEXT,
                          sure
                          REAL
                      )""")  # Süre için REAL (ondalıklı sayı) kullandık
    con.commit()


def sarki_ekle(isim, sanatci, album, produksiyon, sure):
    cursor.execute("INSERT INTO sarkilar VALUES(?,?,?,?,?)", (isim, sanatci, album, produksiyon, sure))
    con.commit()
    print(f"{isim} başarıyla eklendi.")


def sarki_sil(isim):
    cursor.execute("DELETE FROM sarkilar WHERE isim = ?", (isim,))
    con.commit()
    print(f"{isim} arşivden silindi.")


def toplam_sure_hesapla():
    # SQL'in SUM fonksiyonu ile tüm süreleri topluyoruz
    cursor.execute("SELECT SUM(sure) FROM sarkilar")
    toplam = cursor.fetchone()[0]  # Tek bir sonuç döneceği için fetchone kullandık

    if toplam:
        print(f"Arşivdeki toplam şarkı süresi: {toplam} dakika")
    else:
        print("Arşiv boş.")


# Uygulama Testi
tablo_olustur()

# Örnek veriler ekleyelim
sarki_ekle("Boşver", "Nilüfer", "Nilüfer'le", "Müzik Ltd", 3.45)
sarki_ekle("Unutamadım", "Barış Manço", "Halhal", "Emre Plak", 4.12)

toplam_sure_hesapla()

# Bir şarkıyı silelim
# sarki_sil("Boşver")