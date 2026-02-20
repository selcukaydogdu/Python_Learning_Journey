# 1. Ana Sınıf: Hayvan

class Hayvan:
    def __init__(self, isim, tur, yas):
        self.isim = isim
        self.tur = tur
        self.yas = yas

    def yemek_ye(self):
        print(f"{self.isim} şu an besleniyor...")

    def uyu(self):
        print(f"{self.isim} şu an uyuyor...")

    def bilgiler(self):
        print(f"İsim: {self.isim}\nTür: {self.tur}\nYaş: {self.yas}")

# 2. Köpek Sınıfı (Miras Alan)

class Kopek(Hayvan):
    def __init__(self, isim, tur, yas, sadakat_puani):
        # super() fonksiyonu ana sınıfın __init__ metodunu çalıştırır
        super().__init__(isim, tur, yas)
        self.sadakat_puani = sadakat_puani

    def havla(self):
        print(f"{self.isim} havlıyor: Hav Hav!")

    # Bilgileri güncelleme (Override)
    def bilgiler(self):
        super().bilgiler()
        print(f"Sadakat Puanı: {self.sadakat_puani}")

# 3. Kuş Sınıfı (Miras Alan)

class Kus(Hayvan):
    def __init__(self, isim, tur, yas, kanat_acikligi):
        super().__init__(isim, tur, yas)
        self.kanat_acikligi = kanat_acikligi

    def uc(self):
        print(f"{self.isim} kanatlarını açtı ({self.kanat_acikligi} cm) ve uçuyor...")

    def öt(self):
        print(f"{self.isim} cikliyor...")

# 4. At Sınıfı (Miras Alan)

class At(Hayvan):
    def __init__(self, isim, tur, yas, max_hiz):
        super().__init__(isim, tur, yas)
        self.max_hiz = max_hiz

    def kos(self):
        print(f"{self.isim} dörtnala koşuyor! Maksimum hız: {self.max_hiz} km/s")

# Nesneleri oluşturalım
kopek1 = Kopek("Karabaş", "Kangal", 4, 100)
kus1 = Kus("Maviş", "Muhabbet Kuşu", 2, 15)
at1 = At("Şahbatur", "İngiliz Atı", 6, 70)

print("--- Köpek İşlemleri ---")
kopek1.bilgiler()
kopek1.havla()

print("\n--- Kuş İşlemleri ---")
kus1.yemek_ye() # Miras alınan metod
kus1.uc()      # Kendine özel metod

print("\n--- At İşlemleri ---")
at1.kos()