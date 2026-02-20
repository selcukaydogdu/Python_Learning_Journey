import random
import time

class Kumanda() :


    def __init__(self,tv_durum = "Kapalı", tv_ses = 0, kanal_listesi= ["Trt"],kanal = "Trt") :

        self.tv_durum = tv_durum
        self.tv_ses = tv_ses
        self.kanal_listesi = kanal_listesi
        self.kanal = kanal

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
    else :
        print("Geçersiz İşlem....")





