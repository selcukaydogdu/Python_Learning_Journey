import sqlite3

con = sqlite3.connect("kütüphane.db")
cursor = con.cursor()

def tablo_oluştur():
    cursor.execute("CREATE TABLE IF NOT EXISTS kitaplık (İsim TEXT, Yazar TEXT, Yayınevi TEXT, Sayfa_Sayısı INT)")
    con.commit()

def deger_ekle(isim, yazar, yayinevi, sayfa_sayisi):
    # Verileri güvenli şekilde (?) ekliyoruz
    cursor.execute("INSERT INTO kitaplık VALUES(?, ?, ?, ?)", (isim, yazar, yayinevi, sayfa_sayisi))
    con.commit()

def verileri_al():
    cursor.execute("Select * From kitaplık")
    data = cursor.fetchall()
    print("Kitaplık Tablosunun bilgileri.....")
    for i in data:
        print(i)

def verileri_al2():
    cursor.execute("Select İsim,Yazar From kitaplık") # Sadece İsim ve Yazar özelliklerini alıyoruz.
    data = cursor.fetchall()
    print("Kitaplık Tablosunun bilgileri.....")
    for i in data:
        print(i)
verileri_al2()
con.close()