

import random
import time

class Kumanda() :


    def __init__(self,tv_durum = "Kapalı", tv_ses = 0, kanal_listesi= ["Trt"],kanal = "Trt") :

        self.tv_durum = tv_durum
        self.tv_ses = tv_ses
        self.kanal_listesi = kanal_listesi
        self.kanal = kanal

        # Yeni Özellik: Uygulamalar (Sözlük yapısı)
        self.uygulamalar = {"Netflix": "Kapalı", "YouTube": "Kapalı", "Prime Video": "Kapalı"}

    def __str__(self):
        uygulama_durumu = ", ".join([f"{k}({v})" for k, v in self.uygulamalar.items()])
        return (f"TV Durumu: {self.tv_durum}\n"
                f"Ses: {self.tv_ses}\n"
                f"Kanal Listesi: {self.kanal_listesi}\n"
                f"Şu anki Yayın: {self.kanal}\n"
                f"Uygulamalar: {uygulama_durumu}\n")

    def tv_ac(self):
        if (self.tv_durum == "Açık"):
            print("TV Zaten Açık...")
        else :
            print("TV Açılıyor...")
            self.tv_durum = "Açık"
    def tv_kapat (self) :
        if (self.tv_durum == "Kapalı"):
            print("TV Zaten Kapalı...")
        else :
            print("TV Kapanıyor...")
            self.tv_durum = "Kapalı"

    def ses_ayarları (self) :

        while (True) :
            cevap = input("Sesi Azalt: '<'\n Sesi Artır:'>'\n Çıkış : Çıkış")
            if (cevap == "<") :
                if (self.tv_ses != 0) :
                    self.tv_ses -= 1
                    print("Ses :",self.tv_ses)
            elif (cevap == ">" ) :
                if (self.tv_ses != 31) :
                    self.tv_ses += 1
                    print("Ses:",self.tv_ses)
            else :
                print("Ses Güncellendi :",self.tv_ses)
                break

    def kanal_ekle(self,kanal_ismi):
        print("Kanal Ekleniyor....")
        time.sleep(1)

        self.kanal_listesi.append(kanal_ismi)
        print("Kanal Eklendi...")
    def rastgele_kanal (self) :
        rastgele = random.randint(0,len(self.kanal_listesi)-1)
        self.kanal = self.kanal_listesi[rastgele]
        print("Şu anki Kanal :",self.kanal)

    def __len__(self):
        return len(self.kanal_listesi)

    def __str__(self):
        return "TV Durumu:{}\n TV Ses: {}\n Kanal Listesi : {}\n Şu anki Kanal : {}\n".format(self.tv_durum,self.tv_ses,self.kanal_listesi,self.kanal)

    # Ek 1. Metod: Sessize Alma Özelliği
    def sessize_al(self):
        if not hasattr(self, "eski_ses"):  # Daha önce sessize alınmış mı kontrolü
            self.eski_ses = self.tv_ses
            self.tv_ses = 0
            print("TV Sessize Alındı.")
        else:
            self.tv_ses = self.eski_ses
            del self.eski_ses  # Eski ses bilgisini temizle
            print(f"Ses Geri Açıldı: {self.tv_ses}")

    # Ek 2. Metod: İsme Göre Kanal Değiştirme
    def kanal_degistir(self, yeni_kanal):
        if yeni_kanal in self.kanal_listesi:
            self.kanal = yeni_kanal
            print(f"Kanal Değiştirildi: {self.kanal}")
        else:
            print("Hata: Bu kanal listede bulunmuyor!")

    # Ek 3. Metod: Kanal Silme
    def kanal_sil(self, silinecek_kanal):
        if silinecek_kanal in self.kanal_listesi:
            self.kanal_listesi.remove(silinecek_kanal)
            print(f"{silinecek_kanal} listeden kaldırıldı.")
        else:
            print("Kanal zaten listede yok.")

    # Ek 4. Metod: Uygulama Ekleme
    def uygulama_ac(self, uygulama_adi):
        if self.tv_durum == "Kapalı":
            print("Önce TV'yi açmalısınız!")
            return

        if uygulama_adi in self.uygulamalar:
            print(f"{uygulama_adi} hazırlanıyor...")
            time.sleep(2)
            self.uygulamalar[uygulama_adi] = "Açık"
            self.kanal = uygulama_adi  # Uygulama açılınca kanal ismini uygulama ismi yapalım
            print(f"{uygulama_adi} şu an yayında!")
        else:
            print(f"Hata: {uygulama_adi} bu TV'de yüklü değil.")

kumanda = Kumanda()
print("""

TV Uygulaması

1. TV Aç
2. TV Kapat
3. Ses Ayarları
4. Kanal Ekle
5. Kanal Sayısını Öğrenme
6. Rastgele Kanala Geçme
7. TV Bilgileri
8. Sessize Alma
9. İsme Göre Kanal Değiştirme
10. Kanal Silme
11. Uygulama Açma

Çıkmak İçin "q" ya basın.

""")

while True:
    işlem = input("İşlemi Seçiniz:")

    if (işlem=="q") :
        print("Program Sonlandırılıyor")
        break
    elif (işlem =="1") :
        kumanda.tv_ac()
    elif (işlem =="2") :
        kumanda.tv_kapat()
    elif (işlem == "3") :
        kumanda.ses_ayarları()
    elif (işlem == "4") :
        kanal_isimleri = input("Kanal isimleri ',' ile ayırarak giriniz : ")
        kanal_listesi = kanal_isimleri.split(',')
        for eklenecekler in kanal_listesi :
            kumanda.kanal_ekle(eklenecekler)
    elif (işlem == "5") :
        print("Kanal Sayısı :",len(kumanda))
    elif (işlem == "6") :
        kumanda.rastgele_kanal()
    elif (işlem == "7") :
        print(kumanda)
    elif (işlem == "8"):
        kumanda.sessize_al()
    elif (işlem == "9"):
        isim = input("Gitmek istediğiniz kanal ismini girin: ")
        kumanda.kanal_degistir(isim)
    elif (işlem == "10"):
        isim = input("Silmek istediğiniz kanalın adı: ")
        kumanda.kanal_sil(isim)
    elif (işlem == "11"):
        print("Yüklü Uygulamalar: Netflix, YouTube, Prime Video")
        uygulama = input("Açmak istediğiniz uygulama adını yazın: ")
        # Kullanıcı küçük/büyük harf hatası yapmasın diye baş harfi büyütelim
        kumanda.uygulama_ac(uygulama.capitalize())
    else :
        print("Geçersiz İşlem....")





