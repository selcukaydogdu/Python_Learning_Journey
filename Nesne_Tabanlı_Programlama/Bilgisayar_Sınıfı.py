import time

class Bilgisayar:
    def __init__(self, marka, model, ram, depolama, isletim_sistemi):
        print("Bilgisayar objesi oluşturuluyor...")
        self.marka = marka
        self.model = model
        self.ram = ram
        self.depolama = depolama
        self.isletim_sistemi = isletim_sistemi
        self.durum = "Kapalı"
        self.yuklu_uygulamalar = ["Tarayıcı", "Not Defteri"]

    # 1. __str__ : print(bilgisayar) dendiğinde ne yazacağını belirler
    def __str__(self):
        return f"Marka: {self.marka}\nModel: {self.model}\nRAM: {self.ram}GB\nDepolama: {self.depolama}GB\nİşletim Sistemi: {self.isletim_sistemi}\nDurum: {self.durum}"

    # 2. __len__ : len(bilgisayar) dendiğinde yüklü uygulama sayısını döner
    def __len__(self):
        return len(self.yuklu_uygulamalar)

    # 3. __del__ : Obje silindiğinde (del bilgisayar) çalışır
    def __del__(self):
        print(f"{self.marka} {self.model} sistemden kaldırıldı.")

    # 4. __getitem__ : bilgisayar[0] yazınca listenin ilk uygulamasını getirir
    def __getitem__(self, index):
        return self.yuklu_uygulamalar[index]

    # Normal Metodlar
    def bilgisayar_ac(self):
        if self.durum == "Açık":
            print("Bilgisayar zaten açık.")
        else:
            print("Sistem başlatılıyor...")
            time.sleep(1.5)
            self.durum = "Açık"
            print("Hoş geldiniz.")

    def uygulama_yukle(self, uygulama_adi):
        print(f"{uygulama_adi} yükleniyor...")
        time.sleep(1)
        self.yuklu_uygulamalar.append(uygulama_adi)
        print(f"{uygulama_adi} başarıyla yüklendi.")

# --- Sınıfı Kullanma Kısmı ---

laptop = Bilgisayar("Apple", "MacBook Pro", 16, 512, "macOS")

print("--- Bilgisayar Bilgileri ---")
print(laptop) # __str__ çalışır

print("\n--- Uygulama Bilgisi ---")
print(f"Toplam Uygulama Sayısı: {len(laptop)}") # __len__ çalışır
print(f"İlk Uygulama: {laptop[0]}") # __getitem__ çalışır

laptop.bilgisayar_ac()
laptop.uygulama_yukle("VS Code")

print(f"Güncel Uygulama Sayısı: {len(laptop)}")